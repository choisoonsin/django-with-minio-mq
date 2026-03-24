# Django with MinIO & RabbitMQ - Study Project

## 프로젝트 개요
Django REST Framework 학습 프로젝트. MinIO(오브젝트 스토리지)와 RabbitMQ(메시지 큐)를 함께 구현하며 이해도를 높이는 것이 목표.

## 기술 스택
- Python 3.13
- Django 6.0 + Django REST Framework
- MinIO (S3 호환 오브젝트 스토리지) - Docker
- RabbitMQ (메시지 큐) - Docker (예정)
- SQLite (기본 DB)

## 프로젝트 구조
```
d:\django_with_minio_mq\
├── config/                  # Django 프로젝트 설정
│   ├── settings.py
│   ├── urls.py              # api/ → apps.api.urls로 라우팅
│   └── wsgi.py
├── apps/
│   ├── __init__.py
│   └── api/                 # API 네임스페이스 (앱 아님)
│       ├── __init__.py
│       ├── urls.py          # 하위 도메인 URL 집합
│       ├── todo/            # Todo 도메인 앱
│       │   ├── models.py
│       │   ├── serializers.py
│       │   ├── views.py
│       │   ├── urls.py
│       │   └── admin.py
│       └── files/           # 파일 업로드 도메인 앱 (MinIO 연동, 작업 중)
│           ├── models.py
│           ├── views.py
│           └── ...
├── docker-compose.yml       # MinIO 컨테이너
├── manage.py
└── db.sqlite3
```

## 아키텍처 규칙
- `apps/api/`는 네임스페이스 패키지 (Django 앱 아님, apps.py 없음)
- 각 도메인은 `apps/api/<domain>/` 하위에 독립된 Django 앱으로 생성
- 새 도메인 추가 시: `django-admin startapp <name> apps/api/<name>`
- apps.py의 name은 반드시 전체 경로 (예: `apps.api.todo`)
- INSTALLED_APPS에도 전체 경로로 등록 (예: `apps.api.todo`)

## URL 구조
```
config/urls.py        → api/
apps/api/urls.py      → api/todo/, api/files/, ...
apps/api/todo/urls.py → api/todo/todos/, api/todo/todos/{id}/
```

## 외부 서비스 (Docker)
- MinIO: API 포트 9009(→9000), 콘솔 포트 9001
- RabbitMQ: 예정

## 진행 상황
- [x] Django + DRF 프로젝트 세팅
- [x] Todo CRUD API 완성 (Model → Serializer → ViewSet → Router)
- [x] MinIO Docker 컨테이너 구동
- [x] django-storages + boto3 설정
- [ ] files 앱 - 파일 업로드/다운로드 API
- [ ] RabbitMQ 연동

## 가이드 방식
- 사용자가 직접 hands-on으로 진행 (코드를 직접 대신 작성하지 않음)
- step by step으로 한 단계씩 진행하며 보충 설명 포함
