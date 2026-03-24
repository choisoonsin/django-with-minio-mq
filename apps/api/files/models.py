from django.db import models


class UploadedFile(models.Model):
    """
    MinIO에 업로드된 파일의 메타데이터를 저장하는 모델.

    실제 파일은 MinIO(S3 호환 스토리지)에 저장되고,
    이 모델은 파일의 "정보"만 DB에 기록합니다.

    - file: 실제 파일 데이터. settings.py의 DEFAULT_FILE_STORAGE 설정에 따라
            MinIO 버킷에 자동 업로드됩니다.
            FileField는 내부적으로 storage backend의 save()를 호출하므로,
            django-storages + boto3가 MinIO에 파일을 전송합니다.

    - original_filename: 사용자가 업로드한 원본 파일명.
            MinIO에 저장될 때 파일명이 바뀔 수 있으므로(중복 방지 등)
            원본 이름을 별도로 보관합니다.

    - content_type: 파일의 MIME 타입 (예: image/png, application/pdf).
            나중에 다운로드 시 브라우저가 파일을 올바르게 처리하도록
            Content-Type 헤더에 사용합니다.

    - file_size: 파일 크기(바이트 단위).
            API 응답에서 파일 크기 정보를 제공하기 위해 저장합니다.

    - uploaded_at: 업로드 시각. auto_now_add=True로 생성 시 자동 기록됩니다.
    """
    file = models.FileField(upload_to='uploads/%Y/%m/%d/',)
    original_filename = models.CharField(max_length=255)
    content_type = models.CharField(max_length=100)
    file_size = models.PositiveIntegerField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.original_filename

