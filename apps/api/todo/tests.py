from django.test import TestCase

from .models import Comment, Todo, Tag


class TodoModelTest(TestCase):
    def setUp(self):
        self.todo = Todo.objects.create(
            title='테스트 할 일',
            description='테스트 설명',
        )

    def test_default_values(self):
        """done 기본값은 False, description 기본값은 빈 문자열."""
        todo = Todo.objects.create(title='기본값 테스트')
        self.assertFalse(todo.done)
        self.assertEqual(todo.description, '')

    def test_ordering(self):
        """최신 생성 순(created_at 내림차순)으로 정렬된다."""
        Todo.objects.create(title='두 번째')
        todos = list(Todo.objects.values_list('title', flat=True))
        self.assertEqual(todos[0], '두 번째')
        self.assertEqual(todos[1], '테스트 할 일')

    def test_done_toggle(self):
        """done 필드를 True로 변경할 수 있다."""
        self.todo.done = True
        self.todo.save()
        self.assertTrue(Todo.objects.get(pk=self.todo.pk).done)


class CommentModelTest(TestCase):
    def setUp(self):
        self.todo = Todo.objects.create(title='댓글 테스트용 Todo')
        self.comment = Comment.objects.create(
            todo=self.todo,
            content='첫 번째 댓글',
        )

    def test_comment_belongs_to_todo(self):
        """Comment는 올바른 Todo를 참조한다."""
        self.assertEqual(self.comment.todo, self.todo)

    def test_reverse_relation(self):
        """related_name='comments'로 Todo에서 댓글을 역참조할 수 있다."""
        Comment.objects.create(todo=self.todo, content='두 번째 댓글')
        self.assertEqual(self.todo.comments.count(), 2)

    def test_cascade_delete(self):
        """Todo 삭제 시 연결된 Comment도 함께 삭제된다."""
        todo_pk = self.todo.pk
        self.todo.delete()
        self.assertFalse(Comment.objects.filter(todo_id=todo_pk).exists())

    def test_ordering(self):
        """최신 생성 순(created_at 내림차순)으로 정렬된다."""
        Comment.objects.create(todo=self.todo, content='두 번째 댓글')
        comments = list(self.todo.comments.values_list('content', flat=True))
        self.assertEqual(comments[0], '두 번째 댓글')
        self.assertEqual(comments[1], '첫 번째 댓글')


class TagModelTest(TestCase):
    def setUp(self):
        self.todo1 = Todo.objects.create(title='태그 테스트용 Todo1', done=True)
        self.todo2 = Todo.objects.create(title='태그 테스트용 Todo2')
        self.todo3 = Todo.objects.create(title='태그 테스트용 Todo3')
        self.tag1 = Tag.objects.create(name='tag1')
        self.tag2 = Tag.objects.create(name='tag2')

    def test_add_multiple_tag(self):
        self.todo1.tags.add(self.tag1)
        self.todo1.tags.add(self.tag2)

        tags = list(self.todo1.tags.values_list('name', flat=True))
        self.assertEqual(tags, ['tag1', 'tag2'])

    def test_remove_tag(self):
        """Tag 1개 추가후 삭제 시 카운트는 0이여야 한다."""
        self.todo1.tags.add(self.tag1)
        self.assertEqual(1, self.todo1.tags.count())

        self.todo1.tags.remove(self.tag1)
        self.assertEqual(0, self.todo1.tags.count())


    def test_select_todos_by_tag(self):
        self.todo1.tags.add(self.tag1)
        self.todo2.tags.add(self.tag1)

        todos = self.tag1.todos.all()
        print('todos', todos)
        # todos는 QuerySet 임
        # QuerySet Lazy 처리 함

        # 조회
        print('todos.count', todos.count())
        print('todos.first', todos.first())
        print('todos.last', todos.last())
        print('todos.exists', todos.exists())

        # 필터링
        print('todos.filter', todos.filter(done=False))
        print('todos.exclude', todos.exclude(done=False))
        print('todos.filter_contains', todos.filter(title__contains='Todo2'))

        # 정렬
        print('todos.order_by', todos.order_by('-created_at')) # 내림차순
        print('todos.order_by', todos.order_by('created_at')) # 오름차순
        print('todos.complex_order_by', todos.order_by('done', '-created_at')) # 복합 정렬

        # 특정 필드 추축 values, values_list
        # 슬라이싱
        # 집계 aggregate
        # 단일 객체 조회
        if todos.filter(id=3).exists():
            print('get', todos.get(id=3))
        else:
            print('id 3 없음')

