from django.db import models


class Todo(models.Model):
    """
    할 일(Todo) 항목을 저장하는 모델.

    사용자가 생성한 할 일 목록을 관리합니다.
    완료 여부를 추적하며, 최신 항목이 먼저 조회됩니다.

    - title: 할 일 제목. 핵심 내용을 짧게 요약한 문자열.

    - description: 할 일에 대한 부가 설명. 선택 입력이며 기본값은 빈 문자열.

    - done: 완료 여부. True이면 완료된 항목으로 간주합니다. 기본값은 False.

    - created_at: 항목 생성 시각. auto_now_add=True로 생성 시 자동 기록됩니다.
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    