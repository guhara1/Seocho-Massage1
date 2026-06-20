# 메인 페이지 — 서초구 허브. 모든 키워드를 밀어 넣지 않고 상세 페이지로 연결한다.
# 실제 오프라인 사업장 주소가 없는 방문형 사이트이므로 LocalBusiness 스키마는 사용하지 않는다.
from .site import BASE_URL, BRAND, PHONE, PHONE_DISPLAY
from .pricing import PRICING

_JSONLD = f"""<meta name="naver-site-verification" content="1cb07b563e190319f86bb1d715f84324580426e0" />
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "{BRAND}",
  "url": "{BASE_URL}/",
  "telephone": "{PHONE}",
  "logo": "{BASE_URL}/assets/og-image.png",
  "image": {{
    "@type": "ImageObject",
    "url": "{BASE_URL}/assets/og-image.png",
    "width": 1200,
    "height": 630
  }},
  "description": "서초구 전지역 방문 출장마사지·홈타이 예약 안내",
  "areaServed": {{
    "@type": "AdministrativeArea",
    "name": "서울특별시 서초구"
  }},
  "contactPoint": {{
    "@type": "ContactPoint",
    "telephone": "{PHONE}",
    "contactType": "reservations",
    "areaServed": "KR",
    "availableLanguage": "Korean"
  }}
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "name": "서초구 출장마사지·홈타이 지역별 예약 안내",
  "url": "{BASE_URL}/",
  "description": "서초구 출장마사지·홈타이 예약 전 강남역, 교대, 반포, 방배, 양재 생활권을 확인하세요.",
  "inLanguage": "ko-KR",
  "primaryImageOfPage": {{
    "@type": "ImageObject",
    "url": "{BASE_URL}/assets/og-image.png"
  }}
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{ "@type": "ListItem", "position": 1, "name": "홈", "item": "{BASE_URL}/" }},
    {{ "@type": "ListItem", "position": 2, "name": "서초구 출장마사지", "item": "{BASE_URL}/seoul/seocho/" }}
  ]
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {{
      "@type": "Question",
      "name": "서초구 전지역 방문이 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 지역별 안내에서 서초동, 잠원동, 반포동, 방배동, 양재동, 내곡동 기준으로 확인할 수 있습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "강남역이나 고속터미널역 근처도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "강남역, 교대역, 고속터미널역, 양재역 등 주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "서초1동, 반포2동 같은 번호 동은 왜 따로 없나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "서초1~4동은 서초동, 반포본동·1~4동은 반포동, 방배본동·1~4동은 방배동 대표 페이지에서 통합 안내하여 중복 페이지 위험을 줄입니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "출장마사지와 홈타이는 무엇이 다른가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "출장마사지는 방문형 관리 서비스 전체를 가리키고, 홈타이는 그중 집에서 받는 타이마사지 형태를 말합니다. 자세한 차이는 홈타이 안내에서 확인할 수 있습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "내곡동이나 우면동처럼 차량 이동이 필요한 지역도 되나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "가능합니다. 다만 내곡동, 신원동, 염곡동, 우면동 일부는 차량 이동 기준이 달라 예약 가능 시간과 추가 이동비를 예약 시 먼저 확인해 드립니다."
      }}
    }}
  ]
}}
</script>
"""

_HERO = f"""<section class="hero">
  <div class="hero-inner">
    <p class="hero-badge">Premium Visiting Spa · 서초구 전지역</p>
    <h1>서초구 출장마사지 · 홈타이<br>지역별 예약 안내</h1>
    <p class="hero-lead">샵까지 갈 필요 없이, 계신 곳에서 받는 프리미엄 방문 관리.<br>서초동·반포동·방배동·양재동 어디든 전화 한 통이면 예약이 끝납니다.</p>
    <div class="hero-actions">
      <a class="hero-btn primary" href="tel:{PHONE}">📞 {PHONE_DISPLAY}</a>
      <a class="hero-btn" href="/seoul/seocho/">지역별 안내 보기</a>
    </div>
    <ul class="hero-stats">
      <li><strong>6개</strong><span>대표 동</span></li>
      <li><strong>16개</strong><span>역세권 안내</span></li>
      <li><strong>11개</strong><span>생활권 안내</span></li>
      <li><strong>24시간</strong><span>예약 상담</span></li>
    </ul>
  </div>
</section>
"""

_BODY = f"""
<section id="standard">
<h2>서초구에서 출장마사지를 찾을 때 먼저 확인할 기준</h2>
<p>서초구 출장마사지를 찾는 분들은 보통 현재 위치에서 가까운 방문 가능 지역을 먼저 확인합니다. 서초구는 강남역 남부와 교대역 주변의 업무·법조 생활권, 고속터미널과 반포의 교통·주거 생활권, 방배동과 사당역 인접 생활권, 양재역과 양재시민의숲을 중심으로 한 남부 생활권, 내곡동과 청계산입구역 주변의 차량 이동 생활권이 함께 있는 지역입니다. 그래서 단순히 ‘서초 전지역 가능’만 적기보다 대표동과 역세권, 생활권을 나누어 안내하는 구조가 이용자에게 더 정확합니다. 이 페이지는 서초구 전체 구조를 설명하는 허브 역할을 하며, 더 자세한 내용은 지역별·역세권별·생활권별 안내에서 확인하실 수 있습니다. {BRAND}는 예약 확인부터 방문 관리까지 정해진 절차에 따라 진행하며, 처음 이용하시는 분도 어렵지 않게 예약할 수 있도록 각 단계를 명확하게 안내합니다.</p>
</section>

<section id="difference">
<h2>서초동·반포동·방배동·양재동 생활권 차이</h2>
<p>같은 서초구라도 동마다 주거 형태와 생활 리듬이 다릅니다. 서초동은 강남역 남부, 교대역, 서초역, 남부터미널역으로 이어지는 업무·법조 생활권이 중심이고, 반포동은 고속터미널과 반포한강공원, 서래마을을 아우르는 교통·주거 생활권입니다. 방배동은 방배역·내방역·사당역 인접권의 조용한 주거지 성격이 강하고, 양재동은 양재역과 양재시민의숲, 말죽거리, AT센터를 끼고 있는 남부 생활권입니다. 잠원동은 잠원역과 한강변 주거지, 내곡동은 청계산입구역과 신원·염곡 차량 이동권이 특징입니다. 생활권이 다르면 방문 시간대와 공간 준비, 이동 기준도 달라지므로, 본인 지역의 특성을 먼저 확인한 뒤 예약하시는 편이 좋습니다.</p>
</section>

<section id="areas">
<h2>대표동별 방문 가능 지역 안내</h2>
<p>서초구 지역 안내는 서초동, 잠원동, 반포동, 방배동, 양재동, 내곡동 여섯 개 대표 동을 중심으로 구성됩니다. 서초1동부터 서초4동, 반포본동과 반포1~4동, 방배본동과 방배1~4동, 양재1·2동처럼 번호로 나뉜 행정동은 별도 페이지를 만들지 않고 각 대표 동 페이지에서 통합해 안내합니다. 같은 생활권을 잘게 쪼개 비슷한 내용을 반복하기보다, 대표 동 단위로 묶어 생활권 특징과 방문 조건을 한 번에 설명하는 편이 정확하기 때문입니다.</p>
<ul class="card-grid">
<li><a href="/seoul/seocho/seocho-dong-chuljangmassage/">서초동</a></li>
<li><a href="/seoul/seocho/jamwon-dong-chuljangmassage/">잠원동</a></li>
<li><a href="/seoul/seocho/banpo-dong-chuljangmassage/">반포동</a></li>
<li><a href="/seoul/seocho/bangbae-dong-chuljangmassage/">방배동</a></li>
<li><a href="/seoul/seocho/yangjae-dong-chuljangmassage/">양재동</a></li>
<li><a href="/seoul/seocho/naegok-dong-chuljangmassage/">내곡동</a></li>
</ul>
<p>서초구 전체 구조가 궁금하시면 <a href="/seoul/seocho/">서초구 지역별 안내</a>에서 한눈에 확인하실 수 있습니다.</p>
</section>

<section id="stations">
<h2>강남역·교대역·고속터미널역·양재역 역세권 안내</h2>
<p>역세권 안내는 서초구를 지나는 2·3·7·9호선과 신분당선 주요 역을 기준으로 구성합니다. 강남역 출장마사지, 교대역 출장마사지, 고속터미널역 출장마사지, 양재역 출장마사지처럼 실제 검색어와 가까운 제목으로 각 역세권을 안내하며, 환승역도 노선별로 쪼개지 않고 역명 기준 한 페이지만 운영합니다. 각 역 페이지에서는 인근 생활권, 주변 대표 동, 예약 가능 시간, 방문 전 준비사항을 설명합니다.</p>
<ul class="card-grid">
<li><a href="/seoul/seocho/gangnam-station-chuljangmassage/">강남역</a></li>
<li><a href="/seoul/seocho/gyodae-station-chuljangmassage/">교대역</a></li>
<li><a href="/seoul/seocho/seocho-station-chuljangmassage/">서초역</a></li>
<li><a href="/seoul/seocho/nambu-terminal-station-chuljangmassage/">남부터미널역</a></li>
<li><a href="/seoul/seocho/express-bus-terminal-station-chuljangmassage/">고속터미널역</a></li>
<li><a href="/seoul/seocho/yangjae-station-chuljangmassage/">양재역</a></li>
<li><a href="/seoul/seocho/banpo-station-chuljangmassage/">반포역</a></li>
<li><a href="/seoul/seocho/bangbae-station-chuljangmassage/">방배역</a></li>
<li><a href="/seoul/seocho/sadang-station-chuljangmassage/">사당역</a></li>
<li><a href="/seoul/seocho/cheonggyesan-station-chuljangmassage/">청계산입구역</a></li>
</ul>
<p>16개 역세권 전체는 <a href="/seoul/seocho/stations/">역세권 안내</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="check">
<h2>서초구 홈타이 예약 전 확인사항</h2>
<p>서초구 홈타이는 자택, 숙소, 사무실 인근에서 예약 가능 여부를 확인한 뒤 이용하는 방문형 관리 서비스입니다. 예약 전에는 방문 가능 지역, 예약 가능 시간, 추가 이동비, 결제 방식, 취소 기준, 개인정보 처리 기준을 먼저 확인하시는 것이 좋습니다. 강남역과 교대역처럼 접근성이 좋은 지역도 있지만, 내곡동, 신원동, 염곡동, 우면동 일부는 차량 이동 기준이 달라질 수 있어 예약 시 예상 이동 시간과 추가 비용 여부를 함께 안내해 드립니다. 출장마사지와 홈타이의 차이, 처음 이용하는 분을 위한 기준은 <a href="/massage/">출장마사지 안내</a>와 <a href="/guide/">이용가이드</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="policy">
<h2>서초구 페이지 중복 방지 운영 기준</h2>
<p>서초구 홈타이 사이트를 만들 때 가장 중요한 부분은 번호 동을 무리하게 쪼개지 않는 것입니다. 서초1동부터 서초4동, 반포본동과 반포1~4동, 방배본동과 방배1~4동, 양재1·2동을 각각 개별 페이지로 만들면 페이지 수는 늘어나지만 본문이 비슷해질 위험이 큽니다. 그래서 서초동·반포동·방배동·양재동 대표 페이지로 통합하고, 각 페이지 안에서 세부 생활권을 설명하는 방식을 택했습니다. 우면동, 원지동, 염곡동, 신원동은 독립 행정동 페이지로 늘리지 않고 양재동·내곡동 생활권 페이지에서 보조 설명합니다. 강남역, 교대역, 고속터미널역, 양재역, 사당역 같은 환승역은 노선별 페이지로 쪼개지 않고 역명 기준 한 URL만 운영하며, 같은 본문에서 지역명만 바꾸는 방식은 사용하지 않습니다.</p>
</section>

<section id="how">
<h2>서초구 출장마사지 사이트 이용 방법</h2>
<p>이용 방법은 간단합니다. 거주하시거나 머무시는 지역을 대표 동에서 고르고, 위치를 역으로 설명하는 편이 익숙하면 역세권 안내를, 업무·주거·차량 이동 등 생활 성격으로 찾는다면 생활권 안내를 보시면 됩니다. 어느 기준으로 들어오셔도 예약 절차와 비용 기준은 동일하므로, 본인에게 편한 기준 하나만 고르시면 충분합니다. 원하는 관리 유형이 먼저 궁금하다면 <a href="/themes/">테마별 안내</a>를, 코스 구성이 궁금하다면 <a href="/courses/">코스안내</a>를 참고하세요. 위치와 희망 시간이 정해졌다면 예약 전화로 연락 주시면 됩니다.</p>
</section>

<section id="faq">
<h2>자주 묻는 질문</h2>
<div class="faq-item">
<h3>서초구 전지역 방문이 가능한가요?</h3>
<p>예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 지역별 안내에서 서초동, 잠원동, 반포동, 방배동, 양재동, 내곡동 기준으로 확인할 수 있습니다.</p>
</div>
<div class="faq-item">
<h3>강남역이나 고속터미널역 근처도 가능한가요?</h3>
<p>강남역, 교대역, 고속터미널역, 양재역 등 주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다.</p>
</div>
<div class="faq-item">
<h3>서초1동, 반포2동 같은 번호 동은 왜 따로 없나요?</h3>
<p>서초1~4동은 서초동, 반포본동·1~4동은 반포동, 방배본동·1~4동은 방배동 대표 페이지에서 통합 안내하여 중복 페이지 위험을 줄입니다.</p>
</div>
<div class="faq-item">
<h3>출장마사지와 홈타이는 무엇이 다른가요?</h3>
<p>출장마사지는 방문형 관리 서비스 전체를 가리키고, 홈타이는 그중 집에서 받는 타이마사지 형태를 말합니다. 자세한 차이는 <a href="/massage/#hometai">홈타이 안내</a>에서 확인할 수 있습니다.</p>
</div>
<div class="faq-item">
<h3>내곡동이나 우면동처럼 차량 이동이 필요한 지역도 되나요?</h3>
<p>가능합니다. 다만 내곡동, 신원동, 염곡동, 우면동 일부는 차량 이동 기준이 달라 예약 가능 시간과 추가 이동비를 예약 시 먼저 확인해 드립니다.</p>
</div>
</section>

{PRICING}
<section id="contact" class="cta">
<h2>예약문의</h2>
<p>서초구 방문 관리 예약과 상담은 전화로 가장 빠르게 진행됩니다. 위치와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다.</p>
<a class="cta-phone" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
</section>
"""

PAGE = {
    "path": "",
    "title": "서초구 출장마사지｜강남역·교대·반포·양재 홈타이 지역 안내",
    "desc": "서초구 출장마사지·홈타이 예약 전 강남역, 교대, 반포, 방배, 양재 생활권을 확인하세요.",
    "h1": "서초구 출장마사지 · 서초구 홈타이 지역별 예약 안내",
    "body": _BODY,
    "extra_head": _JSONLD,
    "breadcrumb": [],
    "hero": _HERO,
}
