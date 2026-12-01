(function () {
  const { h } = DECK;
  const { title, card, win, chip, abbr } = UI;

  const SHEET_URL = 'https://docs.google.com/spreadsheets/d/11UWsztNUAzAsCmcY5xHck7ts5f2qiOfHCbv2g5KcCpM/edit?usp=sharing';
  const REPO_URL = 'https://github.com/yojulab/learn_Vector-GraphRAGs';
  const PAGES_URL = 'https://yojulab.github.io/learn_Vector-GraphRAGs/';

  // 1. 카툰 에디션 표지 (No Chrome + 우측 cap_00_in.jpg)
  DECK.slide({
    id: 'cover',
    part: 'opening',
    chap: '카툰 에디션 표지',
    theme: 'night',
    dots: true,
    noChrome: true,
    title: '카툰으로 배우는 VectorRAG · Dual-Track GraphRAG 마스터',
    notes: '직장 현장의 AI 기술 이슈 대화 카툰과 함께 VectorRAG에서 Dual-Track GraphRAG · 4계층 EDD까지 완주하는 Cartoon Edition 웹 PPT입니다.',
    build(el, A) {
      const tag = h('div', 'row abs', el);
      tag.style.cssText = 'left:100px;top:85px;width:1080px;gap:12px;flex-wrap:wrap';
      chip(tag, 'Cartoon Edition · 6 Parts', { bg: 'rgba(75,227,166,.16)', fg: '#4BE3A6' });
      chip(tag, 'Any-AI (.env.local)', { bg: 'rgba(47,107,255,.22)', fg: '#9DBBFF' });
      chip(tag, 'Neo4j (v3) & Apache AGE (v4)', { bg: 'rgba(124,92,255,.22)', fg: '#C7B8FF' });
      const sheetA = h('a', 'edu-sheet-btn', tag, '📊 교육 관련 정보 시트 ↗');
      sheetA.href = SHEET_URL; sheetA.target = '_blank'; sheetA.rel = 'noopener noreferrer';
      A(tag, 'fade', 0, { dur: 0.4 });

      const hero = h('div', 'abs', el);
      hero.style.cssText = 'left:100px;top:175px;width:1080px';
      h('div', 'h1', hero, '검색만 하는 AI는 죽었다:<br><span class="hl">카툰으로 끝내는 실전 GraphRAG</span>').style.cssText = 'font-size:56px;line-height:1.18';
      h('div', 'b1', hero, '사내 문서를 줬는데 AI가 거짓말한다? — <b>감으로 고치는 RAG 노가다는 끝났다</b><br>직장 현장 이슈 카툰과 함께 <b>v1~v2 붕괴 → v3(Neo4j) · v4(AGE) · 4계층 EDD</b> 완주').style.cssText = 'margin-top:24px;color:#AEB8D3;font-size:24px';
      A(hero, 'up', 0.12, { dur: 0.55 });

      const qrBox = h('div', 'row abs', el);
      qrBox.style.cssText = 'left:100px;top:475px;gap:20px';
      qrBox.innerHTML = `<a class="qr-slide-card" href="https://www.linkedin.com/in/oh-sanghun-5a5b11b9/" target="_blank" rel="noopener noreferrer">
          <img src="assets/qr_linkedin.svg" alt="LinkedIn QR"><span>LinkedIn</span>
        </a>
        <a class="qr-slide-card" href="https://www.facebook.com/otter.oh" target="_blank" rel="noopener noreferrer">
          <img src="assets/qr_facebook.svg" alt="Facebook QR"><span>Facebook</span>
        </a>`;
      A(qrBox, 'fade', 0.2, { dur: 0.45 });

      const w = win(el, { x: 100, y: 705, w: 1080, h: 255, dark: true, title: 'quickstart.sh — Docker 프로파일 & 단축키' });
      w.body.innerHTML = `<div class="term"><span class="p">$</span>git clone -b develop ${REPO_URL}.git && cd learn_Vector-GraphRAGs
<span class="p">$</span>cp .env.local.example .env.local && cd dockers && ./run.sh --profile core --profile neo4j --profile app up -d
<span class="o"># 단축키: → / Space(다음) · ←(이전) · O(전체 목차) · P(발표자 창) · F(전체 화면)</span></div>`;
      A(w.el, 'up', 0.28, { dur: 0.5 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_00_in.jpg" alt="과정 도입 카툰: 사내 문서 AI 헛소리 원인 → VectorRAG에서 GraphRAG로의 진화">`;
      A(capWrap, 'up', 0.16, { dur: 0.5 });

      abbr(el, [
        ['RAG', 'Retrieval-Augmented Generation'],
        ['CRAG', 'Corrective RAG'],
        ['AGE', 'A Graph Extension'],
        ['QR', 'Quick Response'],
      ], { noChrome: true });
    },
  });

  // 2. 통합 아키텍처 개요
  DECK.slide({
    id: 'target-architecture',
    part: 'opening',
    chap: '통합 아키텍처',
    theme: 'white',
    title: '전체 아키텍처: VectorRAG(v1~v2) vs Dual-Track GraphRAG(v3~v4) + EDD',
    notes: '모든 챕터가 동일한 원천 데이터(datas/raw)와 동일한 5종 Golden Set(datas/eval) 위에서 4개 아키텍처를 비교합니다.',
    build(el, A) {
      const T = title(el, 'SYSTEM ARCHITECTURE', '동일 예제 기반 <span class="hb">v1~v4 아키텍처</span> 및 <span class="hl">4계층 EDD</span> 파이프라인', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const cols = [
        ['PART 1~2 · VectorRAG 기초', 'Ch.01 ~ Ch.07', '단어·문장 벡터화, 4종 청킹, BM25+Dense RRF, HyDE·압축, 멀티홉 한계 체험', '#DCE6FF', '#1E4FD0'],
        ['PART 3 · LangGraph 기준선', 'Ch.08 ~ Ch.09', 'StateGraph 조건부 루프, MemorySaver, v1(Baseline) vs v2(Metadata+CRAG)', '#D5F2E6', '#0B8A5F'],
        ['PART 4 · Dual-Track GraphRAG', 'Ch.10 ~ Ch.13', 'LPG(19노드·310간선), Track A Neo4j(v3), Track B Apache AGE(v4), Self-Healing', '#FDEFD3', '#9A5B00'],
        ['PART 5~6 · EDD & 서빙', 'Ch.14 ~ Ch.18', '5종 Golden Set, Position-Swap Judge, LangFuse CI 게이트, FastAPI & MCP', '#FFE1E1', '#C82333'],
      ];
      cols.forEach(([k, ch, d, bg, fg], i) => {
        const c = card(el, { x: 100 + i * 440, y: 215, w: 410, h: 400, pad: 26 });
        c.innerHTML = `<span class="chip" style="background:${bg};color:${fg}">${ch}</span>
          <div class="h3" style="margin-top:16px">${k}</div>
          <div class="b2" style="margin-top:14px">${d}</div>`;
        A(c, 'up', 0.1 + i * 0.08, { dur: 0.4 });
      });

      const bot = card(el, { x: 100, y: 650, w: 1720, h: 300, pad: 28 });
      bot.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px">
        <div class="h3">공통 실행 기반: <code>.env.local</code> + <code>ai_provider.py (BaseAIProvider)</code></div>
        <a class="viz-pill" href="viz/ch01_stack_matrix.html" target="_blank" rel="noopener noreferrer">🎨 Ch.01 스택 다이어그램 열기 ↗</a>
      </div>
      <div class="b2" style="margin-top:16px">• <b>Any-AI 인터페이스:</b> <code>AI_PROVIDER=ollama | openai | anthropic | gemini | offline</code> 설정만으로 전 챕터 모델 교체<br>
      • <b>경량 Docker 프로파일:</b> 16GB RAM 기준으로 <code>core</code>(PostgreSQL+AGE), <code>neo4j</code>, <code>obs</code>(LangFuse), <code>ollama</code> 선택 기동</div>`;
      A(bot, 'up', 0.42, { dur: 0.4 });

      abbr(el, [
        ['EDD', 'Evaluation-Driven Development'],
        ['BM25', 'Best Matching 25'],
        ['RRF', 'Reciprocal Rank Fusion'],
        ['HyDE', 'Hypothetical Document Embeddings'],
        ['LPG', 'Labeled Property Graph'],
        ['CI', 'Continuous Integration'],
        ['MCP', 'Model Context Protocol'],
        ['RAM', 'Random Access Memory'],
      ]);
    },
  });
})();
