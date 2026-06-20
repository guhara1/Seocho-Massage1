# 색인(인덱싱) 가이드 — 네이버·구글·빙 빠른 등록

도메인: `https://seocho-massage1.pages.dev`

빌드(`python3 build.py`)가 자동 생성하는 파일:

| 파일 | 용도 |
|------|------|
| `sitemap.xml` | 색인 페이지 전체 + `<lastmod>` (구글·네이버·빙 공통) |
| `rss.xml` | 매거진 피드 (네이버·구글 콘텐츠 발견 가속, 모든 페이지에 자동발견 `<link>` 삽입) |
| `robots.txt` | 전체 허용 + Sitemap 경로 명시 |
| `<KEY>.txt` | IndexNow 키 검증 파일 (`content/site.py`의 `INDEXNOW_KEY`) |

## 1. 검색엔진 소유확인 + 사이트맵 제출 (최초 1회)

- **네이버 서치어드바이저** (https://searchadvisor.naver.com)
  - 사이트 등록 → 소유확인(메인페이지 head의 `naver-site-verification` 메타로 자동)
  - 요청 → 사이트맵 제출: `https://seocho-massage1.pages.dev/sitemap.xml`
  - 요청 → RSS 제출: `https://seocho-massage1.pages.dev/rss.xml`
- **구글 서치 콘솔** (https://search.google.com/search-console)
  - 속성 추가 → 사이트맵: `sitemap.xml` 제출
- **빙 웹마스터** (https://www.bing.com/webmasters) — 선택, IndexNow 자동 수신

## 2. IndexNow — 빙·네이버 즉시 통보 (글 올릴 때마다)

구글은 IndexNow 미참여. 빙·네이버·Yandex 등이 참여.

```bash
# 배포가 끝나(키 파일이 도메인에서 열린 뒤) 실행
python3 tools/indexnow.py                  # 전체 일괄 통보 (최초 1회)
python3 tools/indexnow.py https://seocho-massage1.pages.dev/magazine/새글/   # 새 글만
python3 tools/indexnow.py --dry-run        # 전송 없이 대상 확인
```

키를 바꾸려면 `content/site.py`의 `INDEXNOW_KEY`를 수정 → `python3 build.py` → 재배포.

## 3. 구글 Indexing API — 보조 통보 (선택)

구글은 사이트맵 ping이 2023년 폐지됨. 빠른 통보는 Indexing API로.

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/path/service-account.json
python3 tools/google_indexing.py           # 전체
python3 tools/google_indexing.py https://seocho-massage1.pages.dev/magazine/새글/
```

준비: GCP에서 Indexing API 사용 설정 → 서비스 계정 JSON → 서치 콘솔에
서비스 계정 이메일을 **소유자**로 추가 → `pip install google-auth requests`.

## 새 글/페이지 발행 워크플로 (요약)

```bash
python3 build.py                                   # 1) 빌드
git add -A && git commit -m "..." && git push      # 2) 배포(파일 도메인 반영)
python3 tools/indexnow.py <새 URL>                  # 3) 빙·네이버 즉시 통보
python3 tools/google_indexing.py <새 URL>           # 4) (선택) 구글 통보
```

> 사이트맵·RSS는 빌드마다 갱신되므로, 검색엔진이 주기적으로 재크롤하며
> 자연히 신규/변경 페이지를 발견합니다. IndexNow/Indexing API는 그 속도를
> 수 분~수 시간 단위로 앞당기는 즉시 통보 채널입니다.
