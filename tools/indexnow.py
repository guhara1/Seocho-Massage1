#!/usr/bin/env python3
"""IndexNow 즉시 색인 통보 — 빙·네이버(및 Yandex 등 참여 검색엔진)에 URL 변경을 알린다.

구글은 IndexNow에 참여하지 않으므로 별도로 tools/google_indexing.py 를 사용한다.

사용법:
  python tools/indexnow.py                      # sitemap.xml 의 모든 URL 일괄 통보
  python tools/indexnow.py URL [URL ...]        # 특정 URL만 통보 (글 올릴 때마다)
  python tools/indexnow.py --dry-run            # 전송 없이 대상 URL만 출력

전제: 빌드(python3 build.py) 후 "<KEY>.txt" 키 파일이 도메인 루트에서 실제로
열려야 한다(배포 완료 상태). 배포 전 실행 시 검증 실패할 수 있다.
"""
import json
import os
import re
import sys
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from content.site import BASE_URL, INDEXNOW_KEY  # noqa: E402

BASE = BASE_URL.rstrip("/")
HOST = re.sub(r"^https?://", "", BASE).split("/")[0]
KEY_LOCATION = f"{BASE}/{INDEXNOW_KEY}.txt"

# 같은 페이로드를 여러 엔드포인트에 보내도 무방하다(서로 공유하지만 네이버 직접 전송도 보장).
ENDPOINTS = [
    "https://api.indexnow.org/indexnow",
    "https://searchadvisor.naver.com/indexnow",
    "https://www.bing.com/indexnow",
]


def sitemap_urls():
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 python3 build.py 를 실행하세요.")
    with open(path, encoding="utf-8") as f:
        return re.findall(r"<loc>([^<]+)</loc>", f.read())


def submit(urls):
    payload = json.dumps({
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }).encode("utf-8")
    for endpoint in ENDPOINTS:
        req = urllib.request.Request(
            endpoint, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                print(f"  [{resp.status}] {endpoint}  ({len(urls)} URL)")
        except urllib.error.HTTPError as e:
            # 200/202 외 코드: 202=수신, 200=OK, 400=잘못된 요청, 403=키 검증 실패, 422=URL/키 불일치
            print(f"  [{e.code}] {endpoint}  → {e.reason}")
        except urllib.error.URLError as e:
            print(f"  [ERR] {endpoint}  → {e.reason} (네트워크 차단 시 로컬에서 실행)")


def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    urls = args if args else sitemap_urls()
    # 안전장치: 우리 호스트의 URL만 통보
    urls = [u for u in urls if HOST in u]
    if not urls:
        sys.exit("통보할 URL이 없습니다.")
    print(f"호스트: {HOST}")
    print(f"키 위치: {KEY_LOCATION}")
    print(f"대상 URL {len(urls)}개")
    if dry:
        for u in urls:
            print("  -", u)
        return
    submit(urls)
    print("완료. 빙/네이버는 키 파일 검증 후 순차적으로 색인합니다.")


if __name__ == "__main__":
    main()
