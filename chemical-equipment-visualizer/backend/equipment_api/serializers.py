from rest_framework import serializers
from django.contrib.auth.models import User
from .models import EquipmentDataset, EquipmentData


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class EquipmentDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = EquipmentData
        fields = ['id', 'equipment_name', 'equipment_type', 'flowrate', 'pressure', 'temperature']


class EquipmentDatasetSerializer(serializers.ModelSerializer):
    uploaded_by = serializers.StringRelatedField()
    equipment_records = EquipmentDataSerializer(many=True, read_only=True)
    
    class Meta:
        model = EquipmentDataset
        fields = ['id', 'filename', 'uploaded_at', 'uploaded_by', 'total_count', 
                  'avg_flowrate', 'avg_pressure', 'avg_temperature', 'equipment_types',
                  'equipment_records']


class DatasetSummarySerializer(serializers.ModelSerializer):
    uploaded_by = serializers.StringRelatedField()
    
    class Meta:
        model = EquipmentDataset
        fields = ['id', 'filename', 'uploaded_at', 'uploaded_by', 'total_count', 
                  'avg_flowrate', 'avg_pressure', 'avg_temperature', 'equipment_types']
