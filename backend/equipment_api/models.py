from django.db import models
from django.contrib.auth.models import User
import json


class EquipmentDataset(models.Model):
    """Model to store uploaded equipment datasets"""
    
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    filename = models.CharField(max_length=255)
    file = models.FileField(upload_to='datasets/')
    
    # Summary statistics stored as JSON
    total_count = models.IntegerField(default=0)
    avg_flowrate = models.FloatField(default=0.0)
    avg_pressure = models.FloatField(default=0.0)
    avg_temperature = models.FloatField(default=0.0)
    equipment_types = models.JSONField(default=dict)
    
    class Meta:
        ordering = ['-uploaded_at']
        
    def __str__(self):
        return f"{self.filename} - {self.uploaded_at.strftime('%Y-%m-%d %H:%M')}"
    
    def get_summary(self):
        """Return summary statistics as dictionary"""
        return {
            'id': self.id,
            'filename': self.filename,
            'uploaded_at': self.uploaded_at.isoformat(),
            'total_count': self.total_count,
            'avg_flowrate': round(self.avg_flowrate, 2),
            'avg_pressure': round(self.avg_pressure, 2),
            'avg_temperature': round(self.avg_temperature, 2),
            'equipment_types': self.equipment_types
        }


class EquipmentData(models.Model):
    """Model to store individual equipment records"""
    
    dataset = models.ForeignKey(EquipmentDataset, on_delete=models.CASCADE, related_name='equipment_records')
    equipment_name = models.CharField(max_length=255)
    equipment_type = models.CharField(max_length=100)
    flowrate = models.FloatField()
    pressure = models.FloatField()
    temperature = models.FloatField()
    
    class Meta:
        ordering = ['equipment_name']
    
    def __str__(self):
        return f"{self.equipment_name} ({self.equipment_type})"
    
    def to_dict(self):
        """Convert to dictionary for API responses"""
        return {
            'id': self.id,
            'equipment_name': self.equipment_name,
            'type': self.equipment_type,
            'flowrate': self.flowrate,
            'pressure': self.pressure,
            'temperature': self.temperature
        }
