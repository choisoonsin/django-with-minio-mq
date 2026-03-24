from rest_framework import viewsets
from .models import UploadedFile
from .serializers import UploadFileSerializer


class FileViewSet(viewsets.ModelViewSet):
    """
    파일 업로드/조회/삭제를 처리하는 ViewSet.

    ModelViewSet은 아래 Mixin들의 조합이라서 CRUD가 자동 제공됨:
    - CreateModelMixin  → POST   /api/files/     파일 업로드
    - ListModelMixin    → GET    /api/files/     목록 조회
    - RetrieveModelMixin→ GET    /api/files/1/   단건 조회
    - UpdateModelMixin  → PUT    /api/files/1/   수정
    - DestroyModelMixin → DELETE /api/files/1/   삭제

    queryset: 이 ViewSet이 다루는 데이터 범위 (UploadedFile 전체)
    serializer_class: 요청/응답 데이터 변환에 사용할 Serializer
    """

    queryset = UploadedFile.objects.all()
    serializer_class = UploadFileSerializer

    def perform_create(self, serializer): # 오버라이드
        file = self.request.FILES.get('file')
        serializer.save(
            original_filename=file.name,
            content_type=file.content_type,
            file_size=file.size
        )

