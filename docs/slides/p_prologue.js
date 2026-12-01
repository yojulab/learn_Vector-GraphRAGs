(function () {
  const { h } = DECK;
  const { title, card, chip } = UI;

  const SHEET_URL = 'https://docs.google.com/spreadsheets/d/11UWsztNUAzAsCmcY5xHck7ts5f2qiOfHCbv2g5KcCpM/edit?usp=sharing';
  const REPO_URL = 'https://github.com/yojulab/learn_Vector-GraphRAGs';

  DECK.part('prologue', 'Prologue · 강사 소개 & 과정 핵심 (4장)', '#2F6BFF');

  // p.1: 대형 프로필 이미지 + QR + 교육 정보 시트 링크 + 경력 표
  DECK.slide({
    id: 'prologue-profile',
    part: 'prologue',
    chap: '강사 소개 & 경력',
    theme: 'paper',
    title: "Let's AX. — 오상훈 대표 프로필 & 경력 사항",
    notes: '강사 프로필, LinkedIn/Facebook QR, 교육 정보 시트, GitHub 저장소 링크 및 주요 경력 요약입니다.',
    build(el, A) {
      const T = title(el, "LET'S AX. · VECTOR-GRAPHRAGS", '오상훈 대표 <span class="hb">프로필 &amp; 주요 경력</span>', { y: 48 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 195, w: 520, h: 785, pad: 18 });
      left.innerHTML = `<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:#F6EFE4;border-radius:18px;overflow:hidden;border:1.5px solid var(--ln)">
        <img src="assets/profile_ohsanghun.jpg" alt="오상훈 대표 대형 프로필 이미지" style="width:100%;height:100%;object-fit:contain;display:block">
      </div>`;
      A(left, 'up', 0.1, { dur: 0.45 });

      const right = card(el, { x: 650, y: 195, w: 1170, h: 785, pad: 28 });
      right.innerHTML = `<div style="display:flex;justify-content:space-between;align-items:center;gap:20px;padding-bottom:18px;border-bottom:1.5px solid var(--ln)">
        <div>
          <div class="row" style="gap:10px;flex-wrap:wrap">
            <span class="chip" style="background:var(--blue-l);color:var(--blue-d)">Tech-driven Business Architect</span>
            <a class="edu-sheet-pill" href="${SHEET_URL}" target="_blank" rel="noopener noreferrer">📊 교육 관련 정보 시트 ↗</a>
            <a class="edu-sheet-pill" href="${REPO_URL}" target="_blank" rel="noopener noreferrer">💻 GitHub 저장소 ↗</a>
          </div>
          <div class="h3" style="margin-top:12px">오상훈 대표 <span class="b2" style="font-weight:600;color:var(--fg2)">· 22년 차 대형 SI 아키텍트 &amp; AI/RAG 전문 연구원</span></div>
        </div>
        <div style="display:flex;gap:14px;flex:none">
          <a href="https://www.linkedin.com/in/oh-sanghun-5a5b11b9/" target="_blank" rel="noopener noreferrer" style="text-decoration:none;color:inherit;background:#F6F8FC;border:1.5px solid var(--ln);border-radius:14px;padding:10px 14px;text-align:center">
            <img src="assets/qr_linkedin.svg" alt="LinkedIn QR" style="width:104px;height:104px;display:block;margin:0 auto">
            <div class="cap" style="margin-top:6px;font-size:16px;color:var(--blue-d)">LinkedIn</div>
          </a>
          <a href="https://www.facebook.com/otter.oh" target="_blank" rel="noopener noreferrer" style="text-decoration:none;color:inherit;background:#F6F8FC;border:1.5px solid var(--ln);border-radius:14px;padding:10px 14px;text-align:center">
            <img src="assets/qr_facebook.svg" alt="Facebook QR" style="width:104px;height:104px;display:block;margin:0 auto">
            <div class="cap" style="margin-top:6px;font-size:16px;color:var(--blue-d)">Facebook</div>
          </a>
        </div>
      </div>
      <div class="h4" style="margin:18px 0 12px">주요 경력 사항 &amp; 과정 선수 지식</div>
      <table class="tbl">
        <thead><tr><th style="width:220px">구분</th><th>주요 경력 및 과정 정보</th></tr></thead>
        <tbody>
          <tr><td><b>엔터프라이즈 SI</b></td><td>22년 차 대형 SI 프로젝트 리드 (Samsung, SK, LG 등) 및 분산 아키텍처 설계</td></tr>
          <tr><td><b>AI / GraphRAG</b></td><td>점선면 연구소 대표 — VectorRAG · Ontology · Neo4j / Apache AGE 기반 DSS 설계</td></tr>
          <tr><td><b>실전 교육 PM</b></td><td>AI 전문 교육 PM / 누적 <b>7,000시간+</b> 실전 강의 및 기업 AX 컨설팅</td></tr>
          <tr><td><b>사전 필요 지식</b></td><td><b>DevOps</b> (Docker/Compose) · <b>Prompt Engineering</b> · <b>Ontology</b> (LPG 노드·관계 모델링)</td></tr>
          <tr><td><b>교육 정보 &amp; 코드</b></td><td><a href="${SHEET_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--blue-d);font-weight:700">교육 관련 정보 시트 ↗</a> · <a href="${REPO_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--blue-d);font-weight:700">GitHub (learn_Vector-GraphRAGs) ↗</a></td></tr>
        </tbody>
      </table>`;
      A(right, 'up', 0.18, { dur: 0.45 });
    },
  });

  // p.2: AI = Probability (A 키 공개)
  DECK.slide({
    id: 'prologue-probability',
    part: 'prologue',
    chap: 'AI의 본질',
    theme: 'night',
    dots: true,
    title: 'AI = Probability (단축키 A로 공개)',
    notes: "키보드 'A' 키 또는 클릭으로 'Probability'를 공개합니다.",
    build(el, A) {
      const box = h('div', 'abs', el);
      box.style.cssText = 'left:120px;top:240px;width:1680px;text-align:center';
      chip(box, 'PRESS [A] TO REVEAL', { bg: 'rgba(75,227,166,.16)', fg: '#4BE3A6' });

      const eq = h('div', 'prob-eq', box,
        '<span>AI</span><span class="prob-op">=</span><button type="button" class="prob-reveal" data-revealed="false" aria-pressed="false" title="A 키 또는 클릭으로 공개"><span class="prob-word">Probability</span><span class="prob-mask">? (Press A)</span></button>');
      const btn = eq.querySelector('.prob-reveal');
      btn.addEventListener('click', () => {
        const next = btn.getAttribute('data-revealed') !== 'true';
        btn.setAttribute('data-revealed', String(next));
        btn.setAttribute('aria-pressed', String(next));
      });

      h('div', 'b1', box, '확률적 생성과 임베딩 유사도의 한계를 <b>지식그래프(Ontology)와 4계층 EDD 검증</b>으로 통제합니다.').style.cssText = 'margin-top:44px;color:#AEB8D3';
      A(box, 'up', 0.08, { dur: 0.45 });
    },
  });

  // p.3: 6 Parts · 18 Chapters 로드맵 요약
  DECK.slide({
    id: 'prologue-roadmap',
    part: 'prologue',
    chap: '과정 전체 구조',
    theme: 'paper',
    title: '6 Parts · 18 Chapters: 벡터 원리부터 Dual-Track GraphRAG · EDD까지',
    notes: '동일 예제 데이터로 v1~v4를 정량 비교하는 전체 18개 챕터 구성입니다.',
    build(el, A) {
      const T = title(el, 'CURRICULUM ARCHITECTURE', '하나의 동일 예제로 관통하는 <span class="hb">6 Parts · 18 Chapters</span>', { y: 56 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const parts = [
        ['PART 1 · Ch.01~03', '벡터화와 인덱싱', 'Docker 프로파일 · 3D 의미 공간 · 4종 청킹 경계 · pgvector', '#DCE6FF', '#1E4FD0'],
        ['PART 2 · Ch.04~07', '실무 VectorRAG', 'BM25+Dense RRF · HyDE · 문맥 압축 · 멀티홉 한계 · 인용 검증', '#E6E0FF', '#4D2FD0'],
        ['PART 3 · Ch.08~09', 'LangGraph 기준선', 'StateGraph 조건부 루프 · MemorySaver · VectorRAG v1 vs v2(CRAG)', '#D5F2E6', '#0B8A5F'],
        ['PART 4 · Ch.10~13', 'Dual-Track GraphRAG', 'LPG 온톨로지 · Neo4j(v3) · Apache AGE(v4) · Self-Healing Cypher', '#FDEFD3', '#9A5B00'],
        ['PART 5 · Ch.14~16', '4계층 EDD & 벤치마크', '5종 Golden Set · 가드레일 · Position-Swap Judge · v1~v4 스코어카드', '#FFE1E1', '#C82333'],
        ['PART 6 · Ch.17~18', 'LLMOps & 프로덕션 서빙', 'LangFuse 실험 · CI 회귀 게이트 · FastAPI · MCP GraphDB · 피드백 루프', '#E0F2FE', '#0369A1'],
      ];
      parts.forEach(([tag, ttl, desc, bg, fg], i) => {
        const col = i % 3, row = Math.floor(i / 3);
        const c = card(el, { x: 100 + col * 585, y: 215 + row * 345, w: 555, h: 310, pad: 26 });
        c.innerHTML = `<span class="chip" style="background:${bg};color:${fg}">${tag}</span>
          <div class="h3" style="margin-top:16px">${ttl}</div>
          <div class="b2" style="margin-top:12px">${desc}</div>`;
        A(c, 'up', 0.08 + i * 0.06, { dur: 0.4 });
      });

      const foot = card(el, { x: 100, y: 905, w: 1720, h: 80, pad: 18 });
      foot.innerHTML = `<div class="b3" style="color:var(--ink)"><b>핵심 원칙:</b> 모든 코드는 <code>.py</code> 단일 형식 + <code>.env.local</code> 통합 설정 + <code>BaseAIProvider</code>(Any-AI)로 동작하며, 각 챕터마다 시각화 HTML(<code>datas/viz/</code>)을 제공합니다.</div>`;
      A(foot, 'up', 0.45, { dur: 0.4 });
    },
  });

  // p.4: VectorRAG 한계를 넘어 검증 가능한 GraphRAG로
  DECK.slide({
    id: 'prologue-goal',
    part: 'prologue',
    chap: '과정 목표',
    theme: 'white',
    title: '단순 Top-K 벡터 검색을 넘어 설명 가능한 GraphRAG 아키텍트로',
    notes: 'VectorRAG의 멀티홉·집계 한계를 체감하고, 인프라 조건에 맞춰 Neo4j 또는 Apache AGE를 선택·검증하는 역량을 기릅니다.',
    build(el, A) {
      const T = title(el, 'LEARNING OUTCOME', '단순 검색을 넘어 <span class="hr">멀티홉 한계 극복</span>과 <span class="hl">정량 검증(EDD)</span>으로', { y: 64 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 240, w: 830, h: 680, pad: 36 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">Naive VectorRAG의 늪</span>
      <div class="h3" style="margin-top:20px">Top-K 유사도만으로는 풀 수 없는 질의</div>
      <div class="b2" style="margin-top:20px">2~3단계 관계 추론(멀티홉), 전체 등장 횟수 집계(Count/Top-N), 엄격한 출처 근거 검증이 필요한 도메인에서는 <b>단일 벡터 검색만으로는 정확도가 급락</b>합니다.</div>`;
      A(c1, 'up', 0.1, { dur: 0.45 });

      const c2 = card(el, { x: 990, y: 240, w: 830, h: 680, pad: 36 });
      c2.innerHTML = `<span class="chip" style="background:var(--green-l);color:var(--green-d)">과정 완료 후 역량</span>
      <div class="h3" style="margin-top:20px">Dual-Track GraphRAG &amp; EDD 엔지니어</div>
      <div class="b2" style="margin-top:20px"><b>Neo4j(v3)</b>와 <b>PostgreSQL Apache AGE(v4)</b>를 트레이드오프에 따라 선택하고, 4계층 EDD 평가와 Read-Only 가드레일로 <b>프로덕션 수준까지 검증·서빙</b>합니다.</div>`;
      A(c2, 'up', 0.2, { dur: 0.45 });
    },
  });
})();
