from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.db.models import Avg, Count
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.units import inch
import pandas as pd
import io
from datetime import datetime

from .models import EquipmentDataset, EquipmentData
from .serializers import (
    EquipmentDatasetSerializer, 
    DatasetSummarySerializer,
    RegisterSerializer,
    UserSerializer
)


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    """Register a new user"""
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    """Login user and return token"""
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    if user:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data
        })
    return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    """Logout user by deleting token"""
    try:
        request.user.auth_token.delete()
        return Response({'message': 'Successfully logged out'})
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_dataset(request):
    """Upload and process CSV file"""
    if 'file' not in request.FILES:
        return Response({'error': 'No file provided'}, status=status.HTTP_400_BAD_REQUEST)
    
    file = request.FILES['file']
    
    # Validate file extension
    if not file.name.endswith('.csv'):
        return Response({'error': 'Only CSV files are allowed'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # Read CSV file
        df = pd.read_csv(file)
        
        # Validate required columns
        required_columns = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
        if not all(col in df.columns for col in required_columns):
            return Response({
                'error': f'CSV must contain columns: {", ".join(required_columns)}'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Clean data
        df = df.dropna()
        
        # Calculate statistics
        total_count = len(df)
        avg_flowrate = df['Flowrate'].mean()
        avg_pressure = df['Pressure'].mean()
        avg_temperature = df['Temperature'].mean()
        
        # Count equipment types
        equipment_types = df['Type'].value_counts().to_dict()
        
        # Create dataset record
        dataset = EquipmentDataset.objects.create(
            uploaded_by=request.user,
            filename=file.name,
            file=file,
            total_count=total_count,
            avg_flowrate=avg_flowrate,
            avg_pressure=avg_pressure,
            avg_temperature=avg_temperature,
            equipment_types=equipment_types
        )
        
        # Create individual equipment records
        equipment_records = []
        for _, row in df.iterrows():
            equipment_records.append(EquipmentData(
                dataset=dataset,
                equipment_name=row['Equipment Name'],
                equipment_type=row['Type'],
                flowrate=row['Flowrate'],
                pressure=row['Pressure'],
                temperature=row['Temperature']
            ))
        
        EquipmentData.objects.bulk_create(equipment_records)
        
        # Keep only last 5 datasets per user
        user_datasets = EquipmentDataset.objects.filter(uploaded_by=request.user)
        if user_datasets.count() > 5:
            datasets_to_delete = user_datasets[5:]
            for ds in datasets_to_delete:
                ds.delete()
        
        serializer = EquipmentDatasetSerializer(dataset)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dataset_list(request):
    """Get list of all datasets (last 5)"""
    datasets = EquipmentDataset.objects.filter(uploaded_by=request.user)[:5]
    serializer = DatasetSummarySerializer(datasets, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dataset_detail(request, pk):
    """Get detailed dataset with all equipment records"""
    try:
        dataset = EquipmentDataset.objects.get(pk=pk, uploaded_by=request.user)
        serializer = EquipmentDatasetSerializer(dataset)
        return Response(serializer.data)
    except EquipmentDataset.DoesNotExist:
        return Response({'error': 'Dataset not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def dataset_delete(request, pk):
    """Delete a dataset"""
    try:
        dataset = EquipmentDataset.objects.get(pk=pk, uploaded_by=request.user)
        dataset.delete()
        return Response({'message': 'Dataset deleted successfully'}, status=status.HTTP_200_OK)
    except EquipmentDataset.DoesNotExist:
        return Response({'error': 'Dataset not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def generate_pdf_report(request, pk):
    """Generate PDF report for a dataset"""
    try:
        dataset = EquipmentDataset.objects.get(pk=pk, uploaded_by=request.user)
        
        # Create PDF buffer
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a73e8'),
            spaceAfter=30,
            alignment=1  # Center
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#333333'),
            spaceAfter=12,
        )
        
        # Title
        title = Paragraph("Chemical Equipment Analysis Report", title_style)
        elements.append(title)
        elements.append(Spacer(1, 12))
        
        # Dataset Info
        info_data = [
            ['Dataset Information', ''],
            ['Filename:', dataset.filename],
            ['Uploaded By:', str(dataset.uploaded_by)],
            ['Upload Date:', dataset.uploaded_at.strftime('%Y-%m-%d %H:%M:%S')],
            ['Total Equipment Count:', str(dataset.total_count)],
        ]
        
        info_table = Table(info_data, colWidths=[2.5*inch, 4*inch])
        info_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a73e8')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ]))
        
        elements.append(info_table)
        elements.append(Spacer(1, 20))
        
        # Summary Statistics
        summary_heading = Paragraph("Summary Statistics", heading_style)
        elements.append(summary_heading)
        
        summary_data = [
            ['Parameter', 'Average Value', 'Unit'],
            ['Flowrate', f"{dataset.avg_flowrate:.2f}", 'L/min'],
            ['Pressure', f"{dataset.avg_pressure:.2f}", 'bar'],
            ['Temperature', f"{dataset.avg_temperature:.2f}", '°C'],
        ]
        
        summary_table = Table(summary_data, colWidths=[2*inch, 2*inch, 2.5*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4CAF50')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        
        elements.append(summary_table)
        elements.append(Spacer(1, 20))
        
        # Equipment Type Distribution
        type_heading = Paragraph("Equipment Type Distribution", heading_style)
        elements.append(type_heading)
        
        type_data = [['Equipment Type', 'Count', 'Percentage']]
        for eq_type, count in dataset.equipment_types.items():
            percentage = (count / dataset.total_count) * 100
            type_data.append([eq_type, str(count), f"{percentage:.1f}%"])
        
        type_table = Table(type_data, colWidths=[3*inch, 1.5*inch, 2*inch])
        type_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#FF9800')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        
        elements.append(type_table)
        elements.append(PageBreak())
        
        # Detailed Equipment List
        detail_heading = Paragraph("Detailed Equipment List", heading_style)
        elements.append(detail_heading)
        elements.append(Spacer(1, 12))
        
        equipment_data = [['Name', 'Type', 'Flowrate', 'Pressure', 'Temp']]
        for equipment in dataset.equipment_records.all():
            equipment_data.append([
                equipment.equipment_name,
                equipment.equipment_type,
                f"{equipment.flowrate:.1f}",
                f"{equipment.pressure:.1f}",
                f"{equipment.temperature:.1f}"
            ])
        
        equipment_table = Table(equipment_data, colWidths=[2*inch, 1.8*inch, 1.2*inch, 1.2*inch, 1*inch])
        equipment_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#9C27B0')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
        ]))
        
        elements.append(equipment_table)
        
        # Build PDF
        doc.build(elements)
        
        # Get PDF from buffer
        pdf = buffer.getvalue()
        buffer.close()
        
        # Create response
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="equipment_report_{dataset.id}.pdf"'
        response.write(pdf)
        
        return response
        
    except EquipmentDataset.DoesNotExist:
        return Response({'error': 'Dataset not found'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    """Get overall dashboard statistics"""
    user_datasets = EquipmentDataset.objects.filter(uploaded_by=request.user)
    
    total_datasets = user_datasets.count()
    total_equipment = sum(ds.total_count for ds in user_datasets)
    
    # Get most recent dataset
    latest_dataset = user_datasets.first()
    
    stats = {
        'total_datasets': total_datasets,
        'total_equipment': total_equipment,
        'latest_dataset': DatasetSummarySerializer(latest_dataset).data if latest_dataset else None
    }
    
    return Response(stats)
