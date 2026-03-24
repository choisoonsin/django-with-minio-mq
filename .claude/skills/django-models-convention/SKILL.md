---
name: django-models-convention
description: >
  Django models.py 작성 시 컨벤션을 적용합니다.
  새 모델 작성, 기존 모델 리뷰/수정, models.py 컨벤션 점검 요청 시 자동으로 사용합니다.
  예: "models.py 작성해줘", "이 모델 컨벤션 맞게 고쳐줘", "모델 리뷰해줘",
      "UploadedFile 모델 만들어줘", "models.py 컨벤션 체크해줘"
---

# Django models.py 컨벤션 가이드

이 Skill은 Django `models.py` 작성 시 아래 컨벤션을 **반드시** 적용한다.
모델 신규 작성, 기존 모델 수정, 컨벤션 리뷰 모두 동일하게 적용한다.

---

## 1. 클래스 docstring — 필수

모든 `models.Model` 서브클래스에 docstring을 작성한다.

### 구조
```
"""
[한 줄 요약: 이 모델이 무엇을 저장하는지]

[모델의 역할, 관련 시스템, 주의사항 등 상세 설명]

- 필드명: 이 필드가 왜 존재하는지, 어떻게 동작하는지,
          주의할 점이나 연관 설정이 있으면 함께 서술.

- 필드명: ...
"""
```

### 규칙
- 첫 줄: 모델의 핵심 역할을 한 문장으로 요약
- 빈 줄 한 칸 후 모델 전체에 대한 상세 설명
- 빈 줄 한 칸 후 각 필드를 `- 필드명:` 형식으로 설명
- 필드 설명이 길면 들여쓰기(8칸)로 이어서 작성
- 자동 설정되는 필드(auto_now_add 등)는 동작 방식 명시
- 외부 시스템과 연관된 필드(S3, MinIO, 외부 API 등)는 연동 방식 설명

### 예시
```python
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
    file = models.FileField(upload_to="uploads/")
    original_filename = models.CharField(max_length=255)
    content_type = models.CharField(max_length=100)
    file_size = models.PositiveIntegerField()
    uploaded_at = models.DateTimeField(auto_now_add=True)
```

---

## 2. 필드명 suffix 컨벤션 — CharField max_length 자동 적용

필드명의 suffix(끝 단어)에 따라 CharField의 `max_length`를 아래 기준으로 **자동 적용**한다.

| suffix | max_length | 설명 |
|--------|-----------|------|
| `_code` | **10** | 코드성 값 (분류코드, 상태코드 등 짧고 고정된 값) |
| `_name` | **255** | 이름성 값 (사람 이름, 상품명, 기관명 등) |

### 규칙
- `_code`로 끝나는 CharField → `max_length=10`
- `_name`으로 끝나는 CharField → `max_length=255`
- 두 suffix 모두 **CharField여야** 적용 (IntegerField 등 다른 타입은 해당 없음)
- 비즈니스 요구사항상 명확히 다른 길이가 필요한 경우, 주석으로 이유를 명시하고 예외 적용 가능

### 예시
```python
class Department(models.Model):
    """
    부서 정보를 저장하는 모델.

    - dept_code: 부서 식별 코드. 사내 시스템 연동 시 사용하는 고유 코드값.
    - dept_name: 부서 공식 명칭.
    - parent_dept_code: 상위 부서 코드. 계층 구조 표현에 사용.
    """
    dept_code = models.CharField(max_length=10)       # suffix: _code → 10
    dept_name = models.CharField(max_length=255)      # suffix: _name → 255
    parent_dept_code = models.CharField(max_length=10)  # suffix: _code → 10
```

```python
class Product(models.Model):
    """
    상품 정보를 저장하는 모델.

    - product_code: 상품 고유 식별 코드.
    - product_name: 상품 공식 명칭.
    - category_code: 상품 카테고리 분류 코드.
    - brand_name: 브랜드명.
    - description: 상품 상세 설명. (suffix 없음 → max_length 자유 설정)
    """
    product_code = models.CharField(max_length=10)
    product_name = models.CharField(max_length=255)
    category_code = models.CharField(max_length=10)
    brand_name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
```

---

## 3. 컨벤션 리뷰 시 체크리스트

기존 모델을 리뷰할 때 아래 항목을 순서대로 점검한다.

1. **클래스 docstring 존재 여부** — 없으면 추가
2. **docstring 품질** — 모델 역할 설명이 충분한지, 각 필드 설명이 있는지
3. **_code suffix CharField** — max_length=10인지 확인, 아니면 수정
4. **_name suffix CharField** — max_length=255인지 확인, 아니면 수정
5. **예외 처리** — 비즈니스상 다른 max_length가 필요하면 주석으로 이유 명시

리뷰 결과는 아래 형식으로 출력한다:

```
[리뷰 결과]
✅ 통과 항목
  - 클래스 docstring 존재
  - product_code: max_length=10 정상

⚠️ 수정 필요 항목
  - dept_name: max_length=100 → 255로 수정 필요
  - UploadedFile 클래스 docstring 없음 → 추가 필요

[수정된 코드]
... (수정 적용된 전체 모델 코드)
```

---

## 4. 신규 모델 작성 시 흐름

1. 유저가 요청한 모델의 **목적과 필드 목록** 파악
2. 각 필드의 suffix 확인 → `_code`/`_name` 컨벤션 적용
3. 클래스 docstring 작성 (모델 역할 + 각 필드 설명)
4. 완성된 모델 코드 출력