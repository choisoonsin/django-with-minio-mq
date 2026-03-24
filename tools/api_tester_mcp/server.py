"""
Django HTTP API Test MCP Server
Claude Code에서 Django REST API를 테스트하기 위한 MCP 서버
"""

import json
import httpx
from typing import Any
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("django-api-tester")

# ──────────────────────────────────────────────
# 세션 상태 (프로세스 생존 동안 유지)
# ──────────────────────────────────────────────
_state: dict[str, Any] = {
    "base_url": "http://localhost:8000",
    "headers": {"Content-Type": "application/json"},
    "cookies": {},
}


# ──────────────────────────────────────────────
# 설정 도구
# ──────────────────────────────────────────────

@mcp.tool()
def set_base_url(url: str) -> str:
    """
    API 호출에 사용할 base URL을 설정합니다.

    Args:
        url: base URL (예: http://localhost:8000, https://api.example.com)
    """
    _state["base_url"] = url.rstrip("/")
    return f"Base URL 설정 완료: {_state['base_url']}"


@mcp.tool()
def set_header(key: str, value: str) -> str:
    """
    요청 헤더를 추가하거나 수정합니다. JWT 인증 등에 사용합니다.

    Args:
        key: 헤더 이름 (예: Authorization)
        value: 헤더 값 (예: Bearer eyJ...)
    """
    _state["headers"][key] = value
    return f"헤더 설정 완료: {key} = {value}"


@mcp.tool()
def remove_header(key: str) -> str:
    """
    설정된 헤더를 제거합니다.

    Args:
        key: 제거할 헤더 이름
    """
    removed = _state["headers"].pop(key, None)
    if removed:
        return f"헤더 제거 완료: {key}"
    return f"헤더 없음: {key}"


@mcp.tool()
def show_config() -> str:
    """현재 설정된 base URL, 헤더, 쿠키 상태를 출력합니다."""
    return json.dumps({
        "base_url": _state["base_url"],
        "headers": _state["headers"],
        "cookies": _state["cookies"],
    }, ensure_ascii=False, indent=2)


# ──────────────────────────────────────────────
# HTTP 메서드 도구
# ──────────────────────────────────────────────

def _build_url(path: str) -> str:
    if path.startswith("http"):
        return path
    return _state["base_url"] + "/" + path.lstrip("/")


def _format_response(response: httpx.Response) -> str:
    try:
        body = response.json()
        body_str = json.dumps(body, ensure_ascii=False, indent=2)
    except Exception:
        body_str = response.text

    result = {
        "status_code": response.status_code,
        "ok": response.is_success,
        "headers": dict(response.headers),
        "body": body_str,
    }
    return json.dumps(result, ensure_ascii=False, indent=2)


@mcp.tool()
def get(path: str, params: dict | None = None) -> str:
    """
    HTTP GET 요청을 보냅니다.

    Args:
        path: 엔드포인트 경로 (예: /api/users/, /api/users/1/)
        params: 쿼리 파라미터 딕셔너리 (예: {"page": 1, "search": "kim"})
    """
    url = _build_url(path)
    with httpx.Client(cookies=_state["cookies"]) as client:
        response = client.get(url, headers=_state["headers"], params=params or {})
    return _format_response(response)


@mcp.tool()
def post(path: str, body: dict | None = None) -> str:
    """
    HTTP POST 요청을 보냅니다.

    Args:
        path: 엔드포인트 경로 (예: /api/users/)
        body: 요청 바디 딕셔너리 (예: {"username": "tim", "email": "tim@example.com"})
    """
    url = _build_url(path)
    with httpx.Client(cookies=_state["cookies"]) as client:
        response = client.post(url, headers=_state["headers"], json=body or {})
    return _format_response(response)


@mcp.tool()
def put(path: str, body: dict | None = None) -> str:
    """
    HTTP PUT 요청을 보냅니다 (전체 리소스 교체).

    Args:
        path: 엔드포인트 경로 (예: /api/users/1/)
        body: 요청 바디 딕셔너리
    """
    url = _build_url(path)
    with httpx.Client(cookies=_state["cookies"]) as client:
        response = client.put(url, headers=_state["headers"], json=body or {})
    return _format_response(response)


@mcp.tool()
def patch(path: str, body: dict | None = None) -> str:
    """
    HTTP PATCH 요청을 보냅니다 (부분 리소스 수정).

    Args:
        path: 엔드포인트 경로 (예: /api/users/1/)
        body: 수정할 필드만 담은 딕셔너리 (예: {"email": "new@example.com"})
    """
    url = _build_url(path)
    with httpx.Client(cookies=_state["cookies"]) as client:
        response = client.patch(url, headers=_state["headers"], json=body or {})
    return _format_response(response)


@mcp.tool()
def delete(path: str) -> str:
    """
    HTTP DELETE 요청을 보냅니다.

    Args:
        path: 엔드포인트 경로 (예: /api/users/1/)
    """
    url = _build_url(path)
    with httpx.Client(cookies=_state["cookies"]) as client:
        response = client.delete(url, headers=_state["headers"])
    return _format_response(response)


# ──────────────────────────────────────────────
# Django 전용 유틸리티
# ──────────────────────────────────────────────

@mcp.tool()
def django_login(username: str, password: str, login_path: str = "/api/auth/login/") -> str:
    """
    Django 로그인 후 응답의 access 토큰을 Authorization 헤더에 자동 설정합니다.
    응답에 'access' 또는 'token' 키가 있으면 자동으로 Bearer 헤더를 세팅합니다.

    Args:
        username: 로그인 유저명
        password: 비밀번호
        login_path: 로그인 엔드포인트 (기본값: /api/auth/login/)
    """
    url = _build_url(login_path)
    with httpx.Client() as client:
        response = client.post(
            url,
            headers={"Content-Type": "application/json"},
            json={"username": username, "password": password},
        )

    formatted = _format_response(response)

    if response.is_success:
        try:
            data = response.json()
            token = data.get("access") or data.get("token") or data.get("access_token")
            if token:
                _state["headers"]["Authorization"] = f"Bearer {token}"
                return formatted + "\n\n✅ Authorization 헤더 자동 설정 완료"
        except Exception:
            pass

    return formatted


if __name__ == "__main__":
    mcp.run(transport="stdio")