from rest_framework import serializers
from .models import UploadedFile


class UploadFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadedFile
        fields = '__all__'
        read_only_fields = ['original_filename', 'content_type', 'file_size', 'uploaded_at']