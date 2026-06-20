# 바로GO — 서초 출장마사지·홈타이 안내 사이트

서초구 전지역 방문 관리(출장마사지·홈타이) 안내용 정적 사이트입니다.
예약전화: **0508-202-4719**

## 구조

- 정적 HTML 사이트 — 어느 호스팅(GitHub Pages, Netlify, 일반 웹서버)에서든 그대로 서빙 가능
- `build.py` + `content/` 패키지에서 페이지를 생성하는 빌드 방식
- 생성물(각 디렉터리의 `index.html`, `sitemap.xml`, `robots.txt`)도 저장소에 포함

```
build.py            # 빌드 스크립트 (레이아웃·글자수 검사·sitemap 생성)
content/
  site.py           # 상호(바로GO)·전화·BASE_URL·메뉴 구조
  main.py           # 메인 페이지 (+ Organization/WebPage/BreadcrumbList/ImageObject/FAQPage JSON-LD)
  areas.py          # 지역별: 서초구 허브 + 대표 동 6개 (서초·잠원·반포·방배·양재·내곡)
  stations.py       # 역세권별: 허브 + 16개 역 (강남·교대·고속터미널·양재 등)
  living.py         # 생활권별: 허브 + 생활권 11개 + 법정동·생활권 보조 5개
  themes.py         # 테마별: 허브 + 14개 테마
  info.py           # 출장마사지 안내·코스·예약·가이드·후기·고객센터·약관
  magazine.py       # 매거진 허브 + 아티클 (Article JSON-LD)
  about.py          # 운영자 소개 (E-E-A-T)
  pricing.py        # 공용 요금 블록
assets/             # CSS(프리미엄 팔레트·Pretendard), 모바일 내비 JS, 파비콘, OG 이미지
```

## 빌드

```bash
python3 build.py
```

빌드 시 페이지별 본문 글자수 리포트가 출력됩니다.

## URL 구조

```
/                                              메인 (서초구 출장마사지·홈타이)
/seoul/seocho/                                 지역 허브
/seoul/seocho/{dong}-dong-chuljangmassage/     대표 동 6개
/seoul/seocho/stations/                        역세권 허브
/seoul/seocho/{station}-chuljangmassage/       역세권 16개
/seoul/seocho/living/                          생활권 허브
/seoul/seocho/{area}-chuljangmassage/          생활권 11 + 보조 5
/themes/ /courses/ /reservation/ /guide/ /reviews/ /support/ /magazine/ /about/
```

> 메인(키워드 페이지)은 사이트 루트 `/`에 배치합니다. 지시서의 표기 URL
> `/seoul/seocho-gu-chuljangmassage/` 는 메인의 의미상 경로이며, 실제 홈페이지는
> 배포 루트에 위치해야 하므로 `/` 로 둡니다.

## SEO 운영 원칙 (빌드에 강제됨)

- 본문 **2,000자 미만 페이지는 자동 `noindex`** 처리되고 sitemap에서 제외
- 지역은 대표 동 6개만 — 번호 행정동(서초1동·반포2동 등) 페이지 없음
- 우면동·원지동·염곡동·신원동은 단독 페이지 대신 생활권 보조 페이지로 처리
- 역은 역 1개당 페이지 1개 — 환승역도 URL 하나, 노선별·출구별 페이지 없음
- 신논현역(강남구 성격)·예정 노선·미개통역은 단독 색인 페이지로 만들지 않음
- 이수역은 동작구 성격이 있어 방배동 남부 인접 생활권으로 설명
- **지역+역+테마 조합 페이지 없음** (도어웨이 방지)
- 모든 페이지 본문은 페이지별 고유 작성 (지역명만 바꾼 복붙 없음)
- 메타 디스크립션은 80자 이내, 실제 오프라인 주소가 없으므로 LocalBusiness 스키마 미사용

## 디자인

- 프리미엄 다크 럭스 스파 — 웜 오닉스 + 샴페인 골드 팔레트
- 본문은 Pretendard, 디스플레이 헤딩은 Noto Serif KR
- 카드·섹션·요금 카드에 상단 광택 컴포넌트 오버레이

## 배포 전 해야 할 일

1. `content/site.py`의 `BASE_URL`을 실제 도메인으로 변경
2. `python3 build.py` 재실행 (canonical·sitemap·robots.txt에 반영됨)
3. Google Search Console / 네이버 서치어드바이저에 `sitemap.xml` 제출
