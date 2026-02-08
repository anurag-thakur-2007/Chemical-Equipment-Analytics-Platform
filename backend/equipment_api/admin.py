from django.contrib import admin
from .models import EquipmentDataset, EquipmentData


@admin.register(EquipmentDataset)
class EquipmentDatasetAdmin(admin.ModelAdmin):
    list_display = ['filename', 'uploaded_by', 'uploaded_at', 'total_count']
    list_filter = ['uploaded_at', 'uploaded_by']
    search_fields = ['filename', 'uploaded_by__username']
    readonly_fields = ['uploaded_at']


@admin.register(EquipmentData)
class EquipmentDataAdmin(admin.ModelAdmin):
    list_display = ['equipment_name', 'equipment_type', 'flowrate', 'pressure', 'temperature', 'dataset']
    list_filter = ['equipment_type', 'dataset']
    search_fields = ['equipment_name', 'equipment_type']
