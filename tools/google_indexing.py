#!/usr/bin/env python3
"""구글 Indexing API 통보 — 구글은 IndexNow 미참여이므로 별도 처리한다.

구글에 URL 갱신/삭제를 통보한다(urlNotifications:publish). 서비스 계정이 필요하다.

준비:
  1) Google Cloud Console에서 프로젝트 생성 → "Indexing API" 사용 설정
  2) 서비스 계정 생성 → JSON 키 다운로드
  3) Google Search Console에서 해당 속성(도메인)의 "소유자"로 서비스 계정 이메일 추가
  4) pip install google-auth requests   (또는 google-auth만 있어도 동작)

사용법:
  export GOOGLE_APPLICATION_CREDENTIALS=/path/service-account.json
  python tools/google_indexing.py                 # sitemap.xml 의 모든 URL
  python tools/google_indexing.py URL [URL ...]    # 특정 URL
  python tools/google_indexing.py --delete URL     # 색인 삭제 통보

주의: 구글 Indexing API는 공식적으로 JobPosting/BroadcastEvent 대상이지만,
URL 갱신 통보 용도로 널리 쓰인다. 일반 페이지는 사이트맵+IndexNow가 기본,
이 스크립트는 보조 수단이다. 일일 쿼터(기본 200건)에 유의.
"""
import json
import os
import re
import sys
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from content.site import BASE_URL  # noqa: E402

HOST = re.sub(r"^https?://", "", BASE_URL.rstrip("/")).split("/")[0]
ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"
SCOPES = ["https://www.googleapis.com/auth/indexing"]


def get_token():
    cred_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if not cred_path or not os.path.exists(cred_path):
        sys.exit("GOOGLE_APPLICATION_CREDENTIALS 환경변수에 서비스 계정 JSON 경로를 지정하세요.")
    try:
        from google.oauth2 import service_account
        from google.auth.transport.requests import Request
    except ImportError:
        sys.exit("필요 패키지가 없습니다:  pip install google-auth requests")
    creds = service_account.Credentials.from_service_account_file(cred_path, scopes=SCOPES)
    creds.refresh(Request())
    return creds.token


def sitemap_urls():
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 python3 build.py 를 실행하세요.")
    with open(path, encoding="utf-8") as f:
        return re.findall(r"<loc>([^<]+)</loc>", f.read())


def publish(url, token, deleted=False):
    body = json.dumps({
        "url": url,
        "type": "URL_DELETED" if deleted else "URL_UPDATED",
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=body,
        headers={"Authorization": f"Bearer {token}",
                 "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"  [{resp.status}] {url}")
    except urllib.error.HTTPError as e:
        print(f"  [{e.code}] {url} → {e.read().decode('utf-8', 'ignore')[:160]}")
    except urllib.error.URLError as e:
        print(f"  [ERR] {url} → {e.reason}")


def main():
    deleted = "--delete" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--delete"]
    urls = args if args else sitemap_urls()
    urls = [u for u in urls if HOST in u]
    if not urls:
        sys.exit("통보할 URL이 없습니다.")
    token = get_token()
    print(f"대상 URL {len(urls)}개 ({'삭제' if deleted else '갱신'} 통보)")
    for u in urls:
        publish(u, token, deleted)
    print("완료.")


if __name__ == "__main__":
    main()
