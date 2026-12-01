(function () {
  const { h } = DECK;
  const { title, card, abbr , chip } = UI;

  // Ch.10 원리 & 개선 사항
    // PART 4 시작 카툰 Divider
  DECK.slide({
    id: 'p4-div',
    part: 'p4',
    chap: 'PART 4 시작 카툰',
    theme: 'night',
    dots: true,
    title: 'PART 4 시작 · 카툰으로 보는 현장 기술 이슈',
    notes: 'Part 4 도입 카툰: 자유 추출 파편화와 GraphDB 선택 고민 → LPG 온톨로지 & Dual-Track',
    build(el, A) {
      const box = h('div', 'abs', el);
      box.style.cssText = 'left:100px;top:250px;width:1060px';
      chip(box, 'PART 4 · CARTOON INTRO', { bg: 'rgba(255,255,255,.18)', fg: '#fff' });
      h('div', 'h1', box, `LPG 온톨로지 &amp;<br>Dual-Track GraphRAG`).style.cssText = 'margin-top:24px;color:#fff;font-size:66px;line-height:1.18';
      h('div', 'b1', box, `Ch.10 LPG 정규화 · Ch.11 Neo4j(v3) · Ch.12 Apache AGE(v4) · Ch.13 Self-Healing`).style.cssText = 'margin-top:28px;color:rgba(255,255,255,.84)';
      A(box, 'up', 0, { dur: 0.5 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_04_in.jpg" alt="Part 4 도입 카툰: 자유 추출 파편화와 GraphDB 선택 고민 → LPG 온톨로지 & Dual-Track">`;
      A(capWrap, 'up', 0.16, { dur: 0.5 });
    },
  });

DECK.slide({
    id: 'ch10-principle',
    part: 'p4',
    chap: 'Ch.10 원리 · 개선',
    theme: 'paper',
    title: 'Ch.10 원리와 개선: 자유 텍스트 추출의 파편화 → 도메인 온톨로지 & LPG 정규화',
    notes: '온톨로지 없이 LLM에게 그래프 추출을 맡기면 동일 인물이 여러 노드로 쪼개지고 관계명이 난립합니다. 표준 스키마와 별칭 정규화로 이를 해결하는 원리를 설명합니다.',
    build(el, A) {
      const T = title(el, 'PART 4 · CH.10 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">자유 추출 파편화</span> &rarr; <span class="hl">도메인 온톨로지 LPG</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">자유 추출 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">노드 중복 · 관계 난립 · 그래프 불안정</div>
        <div class="b2" style="margin-top:14px">
          • <b>개체 파편화:</b> 동일 인물이 <code>탄지로</code>, <code>카마도 탄지로</code>, <code>Tanjiro</code>로 쪼개져 멀티홉 경로 단절<br><br>
          • <b>관계 동사 폭증:</b> <code>fights</code>, <code>battles</code>, <code>attacks</code> 등이 난립해 Cypher 쿼리 일반화 불가<br><br>
          • <b>시각화 가독성 저하:</b> PyVis 물리 시뮬레이션이 멈추지 않고 흔들려 강의 시연 시 노드 확인 곤란
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <a class="viz-pill" href="viz/ch10_lpg_graph.html" target="_blank" rel="noopener noreferrer">🎨 Ch.10 LPG 그래프 ↗</a>
        </div>
        <div class="h3" style="margin-top:16px">표준 온톨로지 스키마 &amp; 정규화 파이프라인</div>
        <div class="b2" style="margin-top:14px">
          • <b>노드 정규화 (19):</b> <code>인간</code>(13명) · <code>혈귀</code>(6명) 표준 라벨 + 영문/한글 별칭 통합 매핑<br><br>
          • <b>관계 표준화 (310):</b> <code>FIGHTS</code>, <code>PROTECTS</code>, <code>TRAINS</code> 등 24종 대문자 표준 관계 동사 강제<br><br>
          • <b>시각화 개선:</b> 초기 <code>stabilizationIterationsDone</code> 완료 즉시 물리 엔진 자동 고정 + <code>물리 재개/화면 맞춤</code> 컨트롤 제공
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });
    },
  });

  // Ch.10: 온톨로지 & LPG 추출 + PyVis 고정 그래프 iframe
  DECK.slide({
    id: 'ch10-lpg',
    part: 'p4',
    chap: 'Ch.10 온톨로지 실습',
    theme: 'white',
    title: 'Ch.10 도메인 온톨로지 설계 & PyVis LPG 지식그래프 (19 정점 · 310 간선)',
    notes: '비정형 시놉시스를 인간(13)/혈귀(6) 19개 정점과 24종 관계(310개 간선)로 정규화합니다. 우측 그래프는 안정화 후 자동 고정되며 드래그·확대가 가능합니다.',
    build(el, A) {
      const T = title(el, 'PART 4 · CHAPTER 10 HANDS-ON', '도메인 온톨로지 &amp; <span class="hb">LPG 지식그래프</span> (19 노드 · 310 간선)', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 600, h: 740, pad: 24 });
      left.innerHTML = `<div class="h3">LPG 표준 스키마 &amp; 정규화</div>
        <div class="b2" style="margin-top:12px">
          • <b>노드(19):</b> <code>인간</code>(13명, 파랑) · <code>혈귀</code>(6명, 빨강)<br>
          • <b>관계(310):</b> <code>FIGHTS</code>, <code>PROTECTS</code>, <code>TRAINS</code> 등 24종 표준 동사<br>
          • <b>중복 해소:</b> 영문/한글 별칭 통합 &rarr; <code>lpg_knowledge_graph.json</code><br>
          • <b>물리 제어:</b> 안정화 후 자동 정지 + <code>물리 재개/화면 맞춤</code> 버튼
        </div>
        <div class="cmd-box" style="margin-top:16px">
          <div class="term"><span class="p">$</span>python chapters/ch10_ontology_and_lpg_extraction/03_extract_lpg_production.py
<span class="p">$</span>python chapters/ch10_ontology_and_lpg_extraction/04_visualize_demo.py</div>
        </div>
        <div style="margin-top:14px"><a class="viz-pill" href="viz/ch10_lpg_graph.html" target="_blank" rel="noopener noreferrer">🔗 시각화 새 창 열기 (ch10_lpg_graph.html) ↗</a></div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 730, y: 215, w: 1090, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch10_lpg_graph.html" title="Ch.10 LPG 지식그래프 PyVis 시각화" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });
    },
  });

  // Ch.11~13 원리 & 개선 사항
  DECK.slide({
    id: 'ch11-13-principle',
    part: 'p4',
    chap: 'Ch.11~13 원리 · 개선',
    theme: 'white',
    title: 'Ch.11~13 원리와 개선: 단일 VectorRAG 한계 → Dual-Track GraphRAG & Self-Healing Cypher',
    notes: '멀티홉·집계 질의 실패를 Dual-Track GraphRAG(Neo4j v3 / Apache AGE v4)와 의도 라우터·자가 수정 Cypher로 돌파하는 원리를 비교합니다.',
    build(el, A) {
      const T = title(el, 'PART 4 · CH.11~13 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">멀티홉·구문 실패</span> &rarr; <span class="hl">Dual-Track &amp; Self-Healing</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">기존 접근의 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">문맥 절단 · 인프라 부담 · Cypher 오류</div>
        <div class="b2" style="margin-top:14px">
          • <b>멀티홉/집계 붕괴:</b> VectorRAG는 <code>"A의 스승이 훈련시킨 또 다른 제자"</code>나 <code>"혈귀는 총 몇 명?"</code>에서 Top-K 누락으로 오답<br><br>
          • <b>단일 DB 강요:</b> 전용 GraphDB(Neo4j)만 제시하면 기존 PostgreSQL 기반 조직은 도입 장벽 발생<br><br>
          • <b>Text2Cypher 취약성:</b> LLM이 소문자 관계명이나 <code>LIMIT</code> 누락 쿼리를 생성하면 즉시 런타임 예외
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <div class="row" style="gap:8px;flex-wrap:wrap">
            <a class="viz-pill" href="viz/ch11_neo4j_subgraph.html" target="_blank" rel="noopener noreferrer">🎨 Ch.11 ↗</a>
            <a class="viz-pill" href="viz/ch12_age_unified.html" target="_blank" rel="noopener noreferrer">🎨 Ch.12 ↗</a>
            <a class="viz-pill" href="viz/ch13_hybrid_router.html" target="_blank" rel="noopener noreferrer">🎨 Ch.13 ↗</a>
          </div>
        </div>
        <div class="h3" style="margin-top:16px">Dual-Track 아키텍처 &amp; 자가 수정 에이전트</div>
        <div class="b2" style="margin-top:14px">
          • <b>Track A · Neo4j (v3):</b> 26+ HNSW 벡터 인덱스 + <code>Text2CypherRetriever</code>로 깊은 탐색과 시각화 최적화<br><br>
          • <b>Track B · Apache AGE (v4):</b> 단일 PostgreSQL 내 openCypher + SQL <code>cosine_similarity</code>로 별도 VectorDB 제거<br><br>
          • <b>Ch.13 라우터 &amp; Self-Healing:</b> <code>vector/graph/hybrid/abstain</code> 동적 분기 후 Cypher 오류 시 스키마 기반 자동 수정 재실행
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['RDB', 'Relational Database'],
        ['SQL', 'Structured Query Language'],
      ]);
    },
  });

  // Ch.11 & Ch.12 & Ch.13: Dual-Track GraphRAG 실습
  DECK.slide({
    id: 'ch11-12-dual-track',
    part: 'p4',
    chap: 'Ch.11~13 실습',
    theme: 'paper',
    title: 'Ch.11 Track A(Neo4j v3) vs Ch.12 Track B(Apache AGE v4) & Ch.13 Hybrid Router',
    notes: '동일한 LPG 데이터를 Neo4j 전용 GraphDB(v3)와 기존 RDB 기반 PostgreSQL Apache AGE(v4) 두 트랙으로 구현·비교하고 LangGraph 라우터로 통합합니다.',
    build(el, A) {
      const T = title(el, 'PART 4 · CHAPTERS 11 ~ 13 HANDS-ON', 'Dual-Track: <span class="hb">Neo4j (v3)</span> vs <span class="hl">Apache AGE (v4)</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 450, pad: 26 });
      c1.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">Track A · Neo4j 5 + APOC (v3)</div>
        <a class="viz-pill" href="viz/ch11_neo4j_subgraph.html" target="_blank" rel="noopener noreferrer">🎨 Ch.11 관계 분포 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • <code>entity_embeddings_인간/혈귀</code> + <code>rel_embeddings_*</code> <b>26개+ HNSW 벡터 인덱스</b><br>
        • <code>Text2CypherRetriever</code> + <code>CleanOpenAILLM</code>(&lt;think&gt; 태그 제거)<br>
        • 그래프 시각화 및 복잡한 패턴 매칭에 최적화
      </div>
      <div class="cmd-box" style="margin-top:16px">
        <div class="term"><span class="p">$</span>python chapters/ch11_graphrag_track_a_neo4j/01_ingest_neo4j.py</div>
      </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 450, pad: 26 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">Track B · PostgreSQL Apache AGE (v4)</div>
        <a class="viz-pill" href="viz/ch12_age_unified.html" target="_blank" rel="noopener noreferrer">🎨 Ch.12 통합 구조 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • 단일 PostgreSQL 내 <code>demon_slayer</code> openCypher 그래프 + 관계형 임베딩 테이블<br>
        • <code>cosine_similarity(float8[], float8[])</code> In-DB SQL 함수로 별도 VectorDB 제거<br>
        • <b>기존 RDB 트랜잭션·운영 인프라 통합에 최적</b>
      </div>
      <div class="cmd-box" style="margin-top:16px">
        <div class="term"><span class="p">$</span>python chapters/ch12_graphrag_track_b_apache_age/01_ingest_age.py</div>
      </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      const bot = card(el, { x: 100, y: 695, w: 1720, h: 255, pad: 24 });
      bot.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">Ch.13 · LangGraph Hybrid GraphRAG 에이전트 &amp; Self-Healing Cypher</div>
        <a class="viz-pill" href="viz/ch13_hybrid_router.html" target="_blank" rel="noopener noreferrer">🎨 Ch.13 라우팅 · Self-Healing Diff ↗</a>
      </div>
      <div class="b2" style="margin-top:12px">• 질문 의도를 <code>vector</code> / <code>graph</code> / <code>hybrid</code> / <code>abstain</code>으로 동적 분기하고, 실행 오류 시 <code>LIMIT</code>·대문자 관계 타입 등을 자가 수정(<code>01_router_and_self_healing_cypher.py</code>)</div>`;
      A(bot, 'up', 0.28, { dur: 0.4 });
    },
  });

  // PART 4 마무리 카툰 Wrap-up
  DECK.slide({
    id: 'p4-out',
    part: 'p4',
    chap: 'PART 4 마무리 카툰',
    theme: 'paper',
    dots: true,
    title: 'Part 4 핵심 정리 · 카툰으로 정리하는 PART 4',
    notes: 'Part 4 마무리 카툰: Neo4j(v3) & Apache AGE(v4) + Self-Healing Cypher 완성',
    build(el, A) {
      const T = title(el, 'PART 4 · WRAP UP CARTOON', `인프라에 맞춰 선택하는<br><span class='hl'>Dual-Track GraphRAG</span>`, { y: 74, w: 1060 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const box = card(el, { x: 100, y: 275, w: 1060, h: 660, pad: 34 });
      box.innerHTML = `<div class="h3">Part 4 핵심 정리</div>
        <ul style="list-style:none;margin-top:22px;font-size:26px;line-height:1.55;color:var(--fg2)">
          <li style='margin-bottom:16px'><b>1.</b> 인간(13)·혈귀(6) 19노드 · 24종 표준 관계(310간선) LPG 정규화</li><li style='margin-bottom:16px'><b>2.</b> Track A Neo4j(v3) vs Track B PostgreSQL Apache AGE(v4) 동시 구현</li><li style='margin-bottom:16px'><b>3.</b> LangGraph 동적 의도 라우터 + Self-Healing Cypher 자가 복구</li>
        </ul>`;
      A(box, 'up', 0.14, { dur: 0.45 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_04_out.jpg" alt="Part 4 마무리 카툰: Neo4j(v3) & Apache AGE(v4) + Self-Healing Cypher 완성">`;
      A(capWrap, 'up', 0.2, { dur: 0.5 });
    },
  });
})();
