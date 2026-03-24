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

    tags = models.ManyToManyField('Tag', blank=True, related_name='todos')  # Tag로 쓰는경우 인터프리터 언어이기 때문에
    # 컴파일 오류 발생, 문자열로 지정하면 Django가 앱 전체 로딩후 'Tag' 문자열을 실제 클래스로 연결 함

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        # return str(self.__dict__) # _state값 처럼 Django내부 객체 키로 사용하는 값은 제거
        fields = {k: v for k, v in self.__dict__.items() if k != '_state'}
        return str(fields)


class Comment(models.Model):
    """
    Todo 항목에 달린 댓글을 저장하는 모델.

    하나의 Todo에 여러 댓글이 달릴 수 있는 1:N 관계입니다.
    Todo가 삭제되면 연결된 댓글도 함께 삭제됩니다.

    - todo: 이 댓글이 속한 Todo. ForeignKey로 Todo를 참조하며,
            Todo 삭제 시 CASCADE로 함께 삭제됩니다.
            역참조는 todo.comments.all()로 접근합니다.

    - content: 댓글 본문.

    - created_at: 댓글 작성 시각. auto_now_add=True로 생성 시 자동 기록됩니다.
    """
    todo = models.ForeignKey(Todo, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.content} - {self.created_at}'


class Tag(models.Model):
    """

    """
    name = models.CharField(max_length=200, unique=True)