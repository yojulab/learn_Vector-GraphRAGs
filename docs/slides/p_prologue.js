(function () {
  const { h } = DECK;
  const { title, card, chip, abbr } = UI;

  const SHEET_URL = 'https://docs.google.com/spreadsheets/d/11UWsztNUAzAsCmcY5xHck7ts5f2qiOfHCbv2g5KcCpM/edit?usp=sharing';
  const REPO_URL = 'https://github.com/yojulab/learn_Vector-GraphRAGs';

  DECK.part('prologue', 'Prologue · 강사 소개 & 과정 핵심 (7장)', '#2F6BFF');

  // p.1: 대형 프로필 이미지 + QR + 교육 정보 시트 링크 + 경력 표
  DECK.slide({
    id: 'prologue-profile',
    part: 'prologue',
    chap: '강사 소개 & 경력',
    theme: 'paper',
    title: "Let's AX. — 오상훈 대표 프로필 & 경력 사항",
    notes: '강사 프로필, LinkedIn/Facebook QR, 교육 정보 시트, GitHub 저장소 링크 및 주요 경력 요약입니다.',
    build(el, A) {
      const T = title(el, "LET'S AX. · VECTOR-GRAPHRAGS", '오상훈 대표 <span class="hb">프로필 &amp; 주요 경력</span>', { y: 44 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 185, w: 520, h: 750, pad: 18 });
      left.innerHTML = `<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:#F6EFE4;border-radius:18px;overflow:hidden;border:1.5px solid var(--ln)">
        <img src="assets/profile_ohsanghun.jpg" alt="오상훈 대표 대형 프로필 이미지" style="width:100%;height:100%;object-fit:contain;display:block">
      </div>`;
      A(left, 'up', 0.1, { dur: 0.45 });

      const right = card(el, { x: 650, y: 185, w: 1170, h: 750, pad: 26 });
      right.innerHTML = `<div style="display:flex;justify-content:space-between;align-items:center;gap:20px;padding-bottom:16px;border-bottom:1.5px solid var(--ln)">
        <div>
          <div class="row" style="gap:10px;flex-wrap:wrap">
            <span class="chip" style="background:var(--blue-l);color:var(--blue-d)">Tech-driven Business Architect</span>
            <a class="edu-sheet-pill" href="${SHEET_URL}" target="_blank" rel="noopener noreferrer">📊 교육 관련 정보 시트 ↗</a>
            <a class="edu-sheet-pill" href="${REPO_URL}" target="_blank" rel="noopener noreferrer">💻 GitHub 저장소 ↗</a>
          </div>
          <div class="h3" style="margin-top:10px">오상훈 대표 <span class="b2" style="font-weight:600;color:var(--fg2)">· 22년 차 대형 SI 아키텍트 &amp; AI/RAG 전문 연구원</span></div>
        </div>
        <div style="display:flex;gap:14px;flex:none">
          <a href="https://www.linkedin.com/in/oh-sanghun-5a5b11b9/" target="_blank" rel="noopener noreferrer" style="text-decoration:none;color:inherit;background:#F6F8FC;border:1.5px solid var(--ln);border-radius:14px;padding:10px 14px;text-align:center">
            <img src="assets/qr_linkedin.svg" alt="LinkedIn QR" style="width:98px;height:98px;display:block;margin:0 auto">
            <div class="cap" style="margin-top:6px;font-size:15px;color:var(--blue-d)">LinkedIn</div>
          </a>
          <a href="https://www.facebook.com/otter.oh" target="_blank" rel="noopener noreferrer" style="text-decoration:none;color:inherit;background:#F6F8FC;border:1.5px solid var(--ln);border-radius:14px;padding:10px 14px;text-align:center">
            <img src="assets/qr_facebook.svg" alt="Facebook QR" style="width:98px;height:98px;display:block;margin:0 auto">
            <div class="cap" style="margin-top:6px;font-size:15px;color:var(--blue-d)">Facebook</div>
          </a>
        </div>
      </div>
      <div class="h4" style="margin:14px 0 10px">주요 경력 사항 &amp; 과정 선수 지식</div>
      <table class="tbl" style="font-size:21px">
        <thead><tr><th style="width:210px">구분</th><th>주요 경력 및 과정 정보</th></tr></thead>
        <tbody>
          <tr><td><b>엔터프라이즈 SI</b></td><td>22년 차 대형 SI 프로젝트 리드 (Samsung, SK, LG 등) 및 분산 아키텍처 설계</td></tr>
          <tr><td><b>AI / GraphRAG</b></td><td>점선면 연구소 대표 — VectorRAG · Ontology · Neo4j / Apache AGE 기반 DSS 설계</td></tr>
          <tr><td><b>실전 교육 PM</b></td><td>AI 전문 교육 PM / 누적 <b>7,000시간+</b> 실전 강의 및 기업 AX 컨설팅</td></tr>
          <tr><td><b>사전 필요 지식</b></td><td><b>DevOps</b> (Docker/Compose) · <b>Prompt Engineering</b> · <b>Ontology</b> (LPG) · <b>LangGraph</b> (StateGraph)</td></tr>
          <tr><td><b>교육 정보 &amp; 코드</b></td><td><a href="${SHEET_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--blue-d);font-weight:700">교육 관련 정보 시트 ↗</a> · <a href="${REPO_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--blue-d);font-weight:700">GitHub (learn_Vector-GraphRAGs) ↗</a></td></tr>
        </tbody>
      </table>`;
      A(right, 'up', 0.18, { dur: 0.45 });

      abbr(el, [
        ['AX', 'AI Transformation'],
        ['RAG', 'Retrieval-Augmented Generation'],
        ['SI', 'System Integration'],
        ['DSS', 'Decision Support System'],
        ['PM', 'Project Manager'],
        ['LPG', 'Labeled Property Graph'],
      ]);
    },
  });

  // p.2: Natural Language = Vector(Code) (A 키 공개)
  DECK.slide({
    id: 'prologue-vector',
    part: 'prologue',
    chap: 'LLM의 본질',
    theme: 'night',
    dots: true,
    title: 'Natural Language = Vector(Code) (단축키 A로 공개)',
    notes: "키보드 'A' 키 또는 클릭으로 'Vector(Code)'를 공개합니다. 컴퓨터 관점에서 자연어가 벡터(코드)로 계산된다는 핵심 명제에서 출발합니다.",
    build(el, A) {
      const box = h('div', 'abs', el);
      box.style.cssText = 'left:80px;top:220px;width:1760px;text-align:center';
      chip(box, 'PRESS [A] TO REVEAL', { bg: 'rgba(75,227,166,.16)', fg: '#4BE3A6' });

      const eq = h('div', 'prob-eq', box,
        '<span>Natural Language</span>' +
        '<span class="prob-op-wrap"><span class="prob-op-top">컴퓨터 관점</span><span class="prob-op">=</span></span>' +
        '<button type="button" class="prob-reveal" data-revealed="false" aria-pressed="false" title="A 키 또는 클릭으로 공개"><span class="prob-word">Vector(Code)</span><span class="prob-mask">? (Press A)</span></button>');
      const btn = eq.querySelector('.prob-reveal');
      btn.addEventListener('click', () => {
        const next = btn.getAttribute('data-revealed') !== 'true';
        btn.setAttribute('data-revealed', String(next));
        btn.setAttribute('aria-pressed', String(next));
      });

      h('div', 'b1', box, '언어를 <b>고차원 벡터 좌표</b>로 계산하는 LLM의 원리를 이해하고,<br>그 한계를 <b>Ontology(지식그래프)와 4계층 EDD 검증</b>으로 통제합니다.').style.cssText = 'margin-top:48px;color:#AEB8D3;line-height:1.6';
      A(box, 'up', 0.08, { dur: 0.45 });

      abbr(el, [
        ['LLM', 'Large Language Model'],
        ['EDD', 'Evaluation-Driven Development'],
      ]);
    },
  });

  // p.3 (Slide 01): 자연어 Vector 진화 과정 (4단계 진화 다이어그램)
  DECK.slide({
    id: 'prologue-vector-evolution',
    part: 'prologue',
    chap: 'Vector 4단계 진화',
    theme: 'paper',
    title: "자연어 Vector 진화 과정: 단어가 '숫자'에서 '의미의 좌표'가 되기까지",
    notes: 'TF-IDF에서 Word2Vec, BERT, LLM 임베딩까지 4단계 진화와 함께 벡터가 관계의 연결고리를 알지 못한다는 본질적 한계를 짚습니다.',
    build(el, A) {
      const T = title(el, 'PROLOGUE · VECTOR EVOLUTION', "단어가 '숫자'에서 <span class='hb'>'의미의 좌표'</span>가 되기까지", { y: 46 });
      A(T.t, 'up', 0, { dur: 0.4 });
      const sub = h('div', 'b2 abs', el, '글자 일치를 넘어 문맥을 이해하는 <b>4단계 진화</b>');
      sub.style.cssText = 'left:100px;top:172px;color:var(--fg2)';
      A(sub, 'fade', 0.08, { dur: 0.35 });

      // 상단 4단계 진화 흐름 SVG 다이어그램
      const diag = card(el, { x: 100, y: 224, w: 1720, h: 170, pad: 14 });
      diag.innerHTML = `<svg class="diag-svg" viewBox="0 0 1692 142" role="img" aria-label="자연어 벡터 4단계 진화 다이어그램">
        <defs>
          <marker id="arr-v" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#6A728A"/>
          </marker>
        </defs>
        <rect x="10" y="16" width="370" height="110" rx="18" fill="#FFE8E8" stroke="#EF4B4B" stroke-width="2"/>
        <text x="34" y="54" font-size="20" font-weight="800" fill="#C82333">1세대 · 희소 표현 (TF-IDF)</text>
        <text x="34" y="84" font-size="18" fill="#3A4766">[0, 0, 1, 0, 2, 0 ...]</text>
        <text x="34" y="110" font-size="16" font-weight="700" fill="#C82333">빈도 카운트 · 의미 연결 불가</text>

        <line x1="386" y1="71" x2="438" y2="71" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-v)"/>

        <rect x="444" y="16" width="370" height="110" rx="18" fill="#FDEFD3" stroke="#F5A524" stroke-width="2"/>
        <text x="468" y="54" font-size="20" font-weight="800" fill="#9A5B00">2세대 · 정적 벡터 (Word2Vec)</text>
        <text x="468" y="84" font-size="18" fill="#3A4766">King − Man + Woman ≈ Queen</text>
        <text x="468" y="110" font-size="16" font-weight="700" fill="#9A5B00">고정 좌표 · 동음이의어 구분 불가</text>

        <line x1="820" y1="71" x2="872" y2="71" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-v)"/>

        <rect x="878" y="16" width="370" height="110" rx="18" fill="#DCE6FF" stroke="#2F6BFF" stroke-width="2"/>
        <text x="902" y="54" font-size="20" font-weight="800" fill="#1E4FD0">3세대 · 동적 벡터 (BERT)</text>
        <text x="902" y="84" font-size="18" fill="#3A4766">먹는 사과 ≠ 미안한 사과</text>
        <text x="902" y="110" font-size="16" font-weight="700" fill="#1E4FD0">실시간 문맥 반영 · 긴 문서 한계</text>

        <line x1="1254" y1="71" x2="1306" y2="71" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-v)"/>

        <rect x="1312" y="16" width="370" height="110" rx="18" fill="#D5F2E6" stroke="#12B07A" stroke-width="2"/>
        <text x="1336" y="54" font-size="20" font-weight="800" fill="#0B8A5F">4세대 · LLM 임베딩</text>
        <text x="1336" y="84" font-size="18" fill="#3A4766">문단·의도 → 1024~3072D 압축</text>
        <text x="1336" y="110" font-size="16" font-weight="700" fill="#C82333">개체 간 구조적 관계 파악 불가</text>
      </svg>`;
      A(diag, 'up', 0.1, { dur: 0.4 });

      const stages = [
        ['1세대 · 희소 표현 (TF-IDF)', '단어 등장 빈도만 카운트', '의미 연결 불가', '#FFE8E8', '#C82333'],
        ['2세대 · 정적 벡터 (Word2Vec)', '비슷한 단어끼리 좌표 배치', '동음이의어 구분 불가', '#FDEFD3', '#9A5B00'],
        ['3세대 · 동적 벡터 (BERT)', '앞뒤 문맥에 따라 좌표 실시간 변화', '긴 문서 관계 추론 한계', '#DCE6FF', '#1E4FD0'],
        ['4세대 · LLM 임베딩', '문단·의도까지 고차원 압축', '개체 간 구조적 관계 파악 불가', '#D5F2E6', '#0B8A5F'],
      ];
      stages.forEach(([ttl, feat, limit, bg, fg], i) => {
        const c = card(el, { x: 100 + i * 440, y: 422, w: 410, h: 416, pad: 26 });
        c.style.cssText += ';display:flex;flex-direction:column;';
        c.innerHTML = `<span class="chip" style="background:${bg};color:${fg};align-self:flex-start">${ttl.split(' · ')[0]}</span>
          <div class="h4" style="margin-top:16px">${ttl.split(' · ')[1]}</div>
          <div class="b2" style="margin-top:16px;flex:1">• <b>진화:</b> ${feat}</div>
          <div style="margin-top:auto;padding:12px 14px;border-radius:12px;background:var(--red-l);color:var(--red);font-size:20px;font-weight:700">⚠ 한계: ${limit}</div>`;
        A(c, 'up', 0.16 + i * 0.06, { dur: 0.4 });
      });

      const callout = h('div', 'key-callout', el,
        `<span class="kc-badge">핵심 메시지</span><span>벡터는 <b>'의미의 유사도'</b>를 찾지만, <b class="hr">'관계의 연결고리'</b>는 알지 못한다.</span>`);
      A(callout, 'up', 0.42, { dur: 0.4 });

      abbr(el, [
        ['TF-IDF', 'Term Frequency–Inverse Document Frequency'],
        ['BERT', 'Bidirectional Encoder Representations from Transformers'],
      ]);
    },
  });

  // p.4 (Slide 02): RAG 세대별 진화 (3세대 아키텍처 다이어그램)
  DECK.slide({
    id: 'prologue-rag-evolution',
    part: 'prologue',
    chap: 'RAG 3세대 진화',
    theme: 'white',
    title: 'RAG 세대별 진화: 내 문서를 줬는데 AI는 왜 헛소리를 할까?',
    notes: '1세대 Naive RAG에서 2세대 Advanced RAG, 3세대 GraphRAG로 진화하는 구조적 이유를 아키텍처 다이어그램으로 설명합니다.',
    build(el, A) {
      const T = title(el, 'PROLOGUE · RAG EVOLUTION', '내 문서를 줬는데 <span class="hr">AI는 왜 헛소리</span>를 할까?', { y: 46 });
      A(T.t, 'up', 0, { dur: 0.4 });
      const sub = h('div', 'b2 abs', el, '단순 조각 찾기에서 지식 연결 추론으로 진화한 <b>3세대 아키텍처</b>');
      sub.style.cssText = 'left:100px;top:172px;color:var(--fg2)';
      A(sub, 'fade', 0.08, { dur: 0.35 });

      const diag = card(el, { x: 100, y: 224, w: 1720, h: 616, pad: 24 });
      diag.innerHTML = `<svg class="diag-svg" viewBox="0 0 1672 568" role="img" aria-label="RAG 3세대 아키텍처 진화 다이어그램">
        <defs>
          <marker id="arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#6A728A"/>
          </marker>
          <marker id="arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#0B8A5F"/>
          </marker>
        </defs>

        <!-- Row 1: 1세대 Naive RAG -->
        <rect x="8" y="14" width="1656" height="162" rx="20" fill="#FFF5F5" stroke="#F5B7B7" stroke-width="2"/>
        <rect x="28" y="34" width="250" height="44" rx="22" fill="#FDE1E1"/>
        <text x="153" y="63" text-anchor="middle" font-size="21" font-weight="800" fill="#C82333">1세대 · Naive RAG</text>
        <text x="28" y="114" font-size="20" font-weight="700" fill="#0F1B3D">단순 조각 검색</text>
        <text x="28" y="146" font-size="18" fill="#C82333" font-weight="700">⚠ 문맥 단절 · 환각 발생</text>

        <rect x="330" y="54" width="240" height="82" rx="14" fill="#FFFFFF" stroke="#D9DEE8" stroke-width="2"/>
        <text x="450" y="92" text-anchor="middle" font-size="21" font-weight="700" fill="#0F1B3D">문서 자르기</text>
        <text x="450" y="120" text-anchor="middle" font-size="17" fill="#6A728A">(Fixed Chunk)</text>
        <line x1="576" y1="95" x2="646" y2="95" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-r)"/>

        <rect x="654" y="54" width="260" height="82" rx="14" fill="#FFFFFF" stroke="#D9DEE8" stroke-width="2"/>
        <text x="784" y="92" text-anchor="middle" font-size="21" font-weight="700" fill="#0F1B3D">단일 벡터 검색</text>
        <text x="784" y="120" text-anchor="middle" font-size="17" fill="#6A728A">(Top-K Similarity)</text>
        <line x1="920" y1="95" x2="990" y2="95" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-r)"/>

        <rect x="998" y="54" width="220" height="82" rx="14" fill="#FFFFFF" stroke="#D9DEE8" stroke-width="2"/>
        <text x="1108" y="102" text-anchor="middle" font-size="21" font-weight="700" fill="#0F1B3D">LLM 답변 생성</text>
        <line x1="1224" y1="95" x2="1286" y2="95" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-r)"/>

        <rect x="1294" y="48" width="346" height="94" rx="14" fill="#FDE1E1" stroke="#EF4B4B" stroke-width="1.5"/>
        <text x="1467" y="88" text-anchor="middle" font-size="20" font-weight="800" fill="#C82333">문맥 절단 · 관련 없는 청크 혼입</text>
        <text x="1467" y="118" text-anchor="middle" font-size="18" fill="#7F1D1D">→ 근거 없는 헛소리(환각)</text>

        <!-- Row 2: 2세대 Advanced RAG -->
        <rect x="8" y="202" width="1656" height="162" rx="20" fill="#FFFBF2" stroke="#F6D59B" stroke-width="2"/>
        <rect x="28" y="222" width="278" height="44" rx="22" fill="#FDEFD3"/>
        <text x="167" y="251" text-anchor="middle" font-size="21" font-weight="800" fill="#9A5B00">2세대 · Advanced RAG</text>
        <text x="28" y="302" font-size="20" font-weight="700" fill="#0F1B3D">검색 정밀도 최적화</text>
        <text x="28" y="334" font-size="18" fill="#9A5B00" font-weight="700">⚠ 다단계(Multi-Hop) 추론 한계</text>

        <rect x="330" y="242" width="230" height="82" rx="14" fill="#FFFFFF" stroke="#F5A524" stroke-width="2"/>
        <text x="445" y="280" text-anchor="middle" font-size="20" font-weight="700" fill="#0F1B3D">질문 재작성</text>
        <text x="445" y="308" text-anchor="middle" font-size="17" fill="#6A728A">(Query Rewrite)</text>
        <line x1="566" y1="283" x2="620" y2="283" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-r)"/>

        <rect x="628" y="242" width="276" height="82" rx="14" fill="#FFFFFF" stroke="#F5A524" stroke-width="2"/>
        <text x="766" y="280" text-anchor="middle" font-size="20" font-weight="700" fill="#0F1B3D">하이브리드 검색</text>
        <text x="766" y="308" text-anchor="middle" font-size="17" fill="#6A728A">(BM25 + Dense)</text>
        <line x1="910" y1="283" x2="964" y2="283" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-r)"/>

        <rect x="972" y="242" width="246" height="82" rx="14" fill="#FFFFFF" stroke="#F5A524" stroke-width="2"/>
        <text x="1095" y="280" text-anchor="middle" font-size="20" font-weight="700" fill="#0F1B3D">재순위화 (Re-rank)</text>
        <text x="1095" y="308" text-anchor="middle" font-size="17" fill="#6A728A">(Cross-Encoder)</text>
        <line x1="1224" y1="283" x2="1286" y2="283" stroke="#6A728A" stroke-width="3" marker-end="url(#arr-r)"/>

        <rect x="1294" y="236" width="346" height="94" rx="14" fill="#FDEFD3" stroke="#F5A524" stroke-width="1.5"/>
        <text x="1467" y="276" text-anchor="middle" font-size="20" font-weight="800" fill="#9A5B00">단일 문서 정확도는 대폭 향상</text>
        <text x="1467" y="306" text-anchor="middle" font-size="18" fill="#78350F">→ 2~3단계 관계 연결·집계는 실패</text>

        <!-- Row 3: 3세대 GraphRAG -->
        <rect x="8" y="390" width="1656" height="164" rx="20" fill="#F1FBF6" stroke="#12B07A" stroke-width="2.5"/>
        <rect x="28" y="410" width="250" height="44" rx="22" fill="#D5F2E6"/>
        <text x="153" y="439" text-anchor="middle" font-size="21" font-weight="800" fill="#0B8A5F">3세대 · GraphRAG</text>
        <text x="28" y="490" font-size="20" font-weight="700" fill="#0F1B3D">지식 연결 추론</text>
        <text x="28" y="522" font-size="18" fill="#0B8A5F" font-weight="800">✓ 흩어진 문서 간 인과관계 도출</text>

        <rect x="330" y="414" width="265" height="52" rx="12" fill="#DCE6FF" stroke="#2F6BFF" stroke-width="2"/>
        <text x="462" y="447" text-anchor="middle" font-size="20" font-weight="800" fill="#1E4FD0">Vector (의미 검색)</text>
        <rect x="330" y="482" width="265" height="52" rx="12" fill="#E6E0FF" stroke="#7C5CFF" stroke-width="2"/>
        <text x="462" y="515" text-anchor="middle" font-size="20" font-weight="800" fill="#4D2FD0">Graph (관계 탐색)</text>

        <path d="M 600 440 L 642 440 L 642 473 L 682 473" fill="none" stroke="#0B8A5F" stroke-width="3" marker-end="url(#arr-g)"/>
        <path d="M 600 508 L 642 508 L 642 473" fill="none" stroke="#0B8A5F" stroke-width="3"/>

        <rect x="690" y="430" width="274" height="86" rx="14" fill="#FFFFFF" stroke="#12B07A" stroke-width="2"/>
        <text x="827" y="468" text-anchor="middle" font-size="20" font-weight="800" fill="#0B8A5F">하이브리드 컨텍스트 결합</text>
        <text x="827" y="496" text-anchor="middle" font-size="17" fill="#3A4766">(Subgraph + Semantic)</text>
        <line x1="970" y1="473" x2="1032" y2="473" stroke="#0B8A5F" stroke-width="3" marker-end="url(#arr-g)"/>

        <rect x="1040" y="430" width="200" height="86" rx="14" fill="#FFFFFF" stroke="#12B07A" stroke-width="2"/>
        <text x="1140" y="468" text-anchor="middle" font-size="20" font-weight="800" fill="#0F1B3D">관계도 추론</text>
        <text x="1140" y="496" text-anchor="middle" font-size="17" fill="#3A4766">(Multi-Hop)</text>
        <line x1="1246" y1="473" x2="1286" y2="473" stroke="#0B8A5F" stroke-width="3" marker-end="url(#arr-g)"/>

        <rect x="1294" y="426" width="346" height="94" rx="14" fill="#D5F2E6" stroke="#12B07A" stroke-width="2"/>
        <text x="1467" y="466" text-anchor="middle" font-size="20" font-weight="800" fill="#0B8A5F">근거 기반 인과관계 도출</text>
        <text x="1467" y="496" text-anchor="middle" font-size="18" fill="#065F46">→ 멀티홉 · 집계 · 출처 검증 완성</text>
      </svg>`;
      A(diag, 'up', 0.12, { dur: 0.45 });

      const callout = h('div', 'key-callout', el,
        `<span class="kc-badge">핵심 메시지</span><span>1·2세대가 <b>'관련 페이지 펴주기'</b>라면, 3세대 GraphRAG는 <b class="hl">'관계도를 그려 추리하기'</b>다.</span>`);
      A(callout, 'up', 0.35, { dur: 0.4 });

      abbr(el, [
        ['BM25', 'Best Matching 25'],
      ]);
    },
  });

  // p.5 (Slide 03): LLM 에서 성능 향상 (3대 설계 축 다이어그램)
  DECK.slide({
    id: 'prologue-llm-perf',
    part: 'prologue',
    chap: 'LLM 성능 3대 축',
    theme: 'paper',
    title: 'LLM 에서 성능 향상: 모델 재학습 없이 AI 정확도를 극대화하는 3대 설계 축',
    notes: '모델 파인튜닝 없이 Ontology 추론 설계, RAG 최적화, 추론·평가 루프 3대 엔지니어링 축으로 AI 성능을 통제하는 원리를 제시합니다.',
    build(el, A) {
      const T = title(el, 'PROLOGUE · PERFORMANCE ARCHITECTURE', '모델 재학습 없이 <span class="hl">AI 정확도를 극대화</span>하는 3대 설계 축', { y: 46 });
      A(T.t, 'up', 0, { dur: 0.4 });
      const sub = h('div', 'b2 abs', el, '감에 의존하는 프롬프팅을 넘어 <b>구조와 데이터로 제어하는 엔지니어링 전략</b>');
      sub.style.cssText = 'left:100px;top:172px;color:var(--fg2)';
      A(sub, 'fade', 0.08, { dur: 0.35 });

      const pillars = [
        [
          '논리 뼈대',
          '1. Ontology 추론 설계',
          '개체·관계 규칙(Schema)으로 추론 경로를 고정해 <b>환각을 원천 차단</b>',
          'Node · Relation · Constraint',
          '#DCE6FF', '#1E4FD0',
        ],
        [
          '정밀 근거',
          '2. RAG 최적화',
          '문맥 보존 청킹과 <b>Vector + Graph 결합 검색</b>으로 고순도 근거만 실시간 공급',
          'Chunking · Hybrid · GraphRAG',
          '#E6E0FF', '#4D2FD0',
        ],
        [
          '품질 통제',
          '3. 추론 · 평가 루프',
          '단계별 사고(<b>CoT</b>) 유도와 정량 평가 지표(<b>Eval</b>)로 지속적인 품질 개선',
          'CoT · 4-Layer EDD · CI Gate',
          '#D5F2E6', '#0B8A5F',
        ],
      ];

      pillars.forEach(([badge, ttl, desc, foot, bg, fg], i) => {
        const c = card(el, { x: 100 + i * 585, y: 230, w: 550, h: 485, pad: 30 });
        c.style.cssText += ';display:flex;flex-direction:column;';
        c.innerHTML = `<span class="chip" style="background:${bg};color:${fg};align-self:flex-start">${badge}</span>
          <div class="h3" style="margin-top:20px">${ttl}</div>
          <div class="b2" style="margin-top:18px;flex:1;line-height:1.55">${desc}</div>
          <div style="margin-top:auto;padding:12px 16px;border-radius:12px;background:rgba(15,27,61,.05);font-family:var(--mono);font-size:18px;font-weight:700;color:${fg}">${foot}</div>`;
        A(c, 'up', 0.1 + i * 0.08, { dur: 0.4 });
      });

      // 3개 기둥을 하단 핵심 공식으로 수렴시키는 연결 SVG 다이어그램
      const bridge = h('div', 'abs', el);
      bridge.style.cssText = 'left:100px;top:724px;width:1720px;height:132px';
      bridge.innerHTML = `<svg class="diag-svg" viewBox="0 0 1720 132" role="img" aria-label="3대 설계 축이 실전 AI 성능으로 수렴하는 다이어그램">
        <defs>
          <marker id="arr-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#12B07A"/>
          </marker>
        </defs>
        <path d="M 275 8 L 275 56 L 860 56 L 860 112" fill="none" stroke="#1E4FD0" stroke-width="3.5"/>
        <path d="M 860 8 L 860 112" fill="none" stroke="#4D2FD0" stroke-width="3.5" marker-end="url(#arr-p)"/>
        <path d="M 1445 8 L 1445 56 L 860 56" fill="none" stroke="#0B8A5F" stroke-width="3.5"/>
        <circle cx="567" cy="56" r="18" fill="#0F1B3D"/><text x="567" y="63" text-anchor="middle" font-size="22" font-weight="800" fill="#fff">+</text>
        <circle cx="1152" cy="56" r="18" fill="#0F1B3D"/><text x="1152" y="63" text-anchor="middle" font-size="22" font-weight="800" fill="#fff">+</text>
      </svg>`;
      A(bridge, 'fade', 0.34, { dur: 0.4 });

      const callout = h('div', 'key-callout', el,
        `<span class="kc-badge">핵심 공식</span><span>실전 AI 성능 = <b class="hb">Ontology(논리 뼈대)</b> + <b class="hv">RAG 최적화(정밀 근거)</b> + <b class="hl">평가 루프(품질 통제)</b></span>`);
      A(callout, 'up', 0.42, { dur: 0.4 });

      abbr(el, [
        ['CoT', 'Chain-of-Thought'],
        ['Eval', 'Evaluation'],
      ]);
    },
  });

  // p.6: 6 Parts · 18 Chapters 로드맵 요약
  DECK.slide({
    id: 'prologue-roadmap',
    part: 'prologue',
    chap: '과정 전체 구조',
    theme: 'paper',
    title: '6 Parts · 18 Chapters: 벡터 원리부터 Dual-Track GraphRAG · EDD까지',
    notes: '동일 예제 데이터로 v1~v4를 정량 비교하는 전체 18개 챕터 구성입니다.',
    build(el, A) {
      const T = title(el, 'CURRICULUM ARCHITECTURE', '하나의 동일 예제로 관통하는 <span class="hb">6 Parts · 18 Chapters</span>', { y: 48 });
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
        const c = card(el, { x: 100 + col * 585, y: 205 + row * 330, w: 555, h: 300, pad: 24 });
        c.innerHTML = `<span class="chip" style="background:${bg};color:${fg}">${tag}</span>
          <div class="h3" style="margin-top:14px">${ttl}</div>
          <div class="b2" style="margin-top:10px">${desc}</div>`;
        A(c, 'up', 0.08 + i * 0.06, { dur: 0.4 });
      });

      const foot = card(el, { x: 100, y: 874, w: 1720, h: 72, pad: 16 });
      foot.innerHTML = `<div class="b3" style="color:var(--ink)"><b>핵심 원칙:</b> 모든 코드는 <code>.py</code> 단일 형식 + <code>.env.local</code> 통합 설정 + <code>BaseAIProvider</code>(Any-AI)로 동작하며, 각 챕터마다 시각화 HTML(<code>datas/viz/</code>)을 제공합니다.</div>`;
      A(foot, 'up', 0.45, { dur: 0.4 });

      abbr(el, [
        ['RRF', 'Reciprocal Rank Fusion'],
        ['HyDE', 'Hypothetical Document Embeddings'],
        ['CRAG', 'Corrective RAG'],
        ['AGE', 'A Graph Extension'],
        ['LLMOps', 'LLM Operations'],
        ['CI', 'Continuous Integration'],
        ['MCP', 'Model Context Protocol'],
      ]);
    },
  });

  // p.7: VectorRAG 한계를 넘어 검증 가능한 GraphRAG로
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
