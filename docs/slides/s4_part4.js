(function () {
  const { title, card, win } = UI;

  // Ch.10: 온톨로지 & LPG 추출 + PyVis 고정 그래프 iframe
  DECK.slide({
    id: 'ch10-lpg',
    part: 'p4',
    chap: 'Ch.10 온톨로지 & LPG',
    theme: 'white',
    title: 'Ch.10 도메인 온톨로지 설계 & PyVis LPG 지식그래프 (19 정점 · 310 간선)',
    notes: '비정형 시놉시스를 인간(13)/혈귀(6) 19개 정점과 24종 관계(310개 간선)로 정규화합니다. 우측 그래프는 안정화 후 자동 고정되며 드래그·확대가 가능합니다.',
    build(el, A) {
      const T = title(el, 'PART 4 · CHAPTER 10', '도메인 온톨로지 &amp; <span class="hb">LPG 지식그래프</span> (19 노드 · 310 간선)', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 600, h: 740, pad: 24 });
      left.innerHTML = `<div class="h3">LPG 표준 스키마 &amp; 정규화</div>
        <div class="b2" style="margin-top:12px">
          • <b>노드(19):</b> <code>인간</code>(13명, 파랑) · <code>혈귀</code>(6명, 빨강)<br>
          • <b>관계(310):</b> <code>FIGHTS</code>, <code>PROTECTS</code>, <code>TRAINS</code> 등 24종 표준 동사<br>
          • <b>중복 해소:</b> 영문/한글 별칭 통합 &rarr; <code>lpg_knowledge_graph.json</code><br>
          • <b>물리 제어:</b> 안정화 후 자동 정지 + <code>물리 재개/화면 맞춤</code> 버튼
        </div>
        <div class="win dark" style="margin-top:16px;border-radius:12px;padding:12px">
          <div class="term" style="font-size:14px"><span class="p">$</span>python chapters/ch10_ontology_and_lpg_extraction/03_extract_lpg_production.py
<span class="p">$</span>python chapters/ch10_ontology_and_lpg_extraction/04_visualize_demo.py</div>
        </div>
        <div style="margin-top:14px"><a class="viz-pill" href="viz/ch10_lpg_graph.html" target="_blank" rel="noopener noreferrer">↗ 새 창에서 LPG 그래프 열기</a></div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 730, y: 215, w: 1090, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch10_lpg_graph.html" title="Ch.10 LPG 지식그래프 PyVis 시각화" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });
    },
  });

  // Ch.11 & Ch.12: Dual-Track GraphRAG (Neo4j v3 vs Apache AGE v4)
  DECK.slide({
    id: 'ch11-12-dual-track',
    part: 'p4',
    chap: 'Ch.11~12 Dual-Track',
    theme: 'paper',
    title: 'Ch.11 Track A(Neo4j v3) vs Ch.12 Track B(PostgreSQL Apache AGE v4)',
    notes: '동일한 LPG 데이터를 Neo4j 전용 GraphDB(v3)와 기존 RDB 기반 PostgreSQL Apache AGE(v4) 두 트랙으로 구현·비교합니다.',
    build(el, A) {
      const T = title(el, 'PART 4 · CHAPTERS 11 ~ 12', 'Dual-Track: <span class="hb">Neo4j (v3)</span> vs <span class="hl">Apache AGE (v4)</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 450, pad: 26 });
      c1.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center">
        <div class="h3">Track A · Neo4j 5 + APOC (v3)</div>
        <a class="viz-pill" href="viz/ch11_neo4j_subgraph.html" target="_blank" rel="noopener noreferrer">🎨 Ch.11 관계 분포 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • <code>entity_embeddings_인간/혈귀</code> + <code>rel_embeddings_*</code> <b>26개+ HNSW 벡터 인덱스</b><br>
        • <code>Text2CypherRetriever</code> + <code>CleanOpenAILLM</code>(&lt;think&gt; 태그 제거)<br>
        • 그래프 시각화 및 복잡한 패턴 매칭에 최적화
      </div>
      <div class="win dark" style="margin-top:16px;border-radius:12px;padding:12px">
        <div class="term" style="font-size:14px"><span class="p">$</span>python chapters/ch11_graphrag_track_a_neo4j/01_ingest_neo4j.py</div>
      </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 450, pad: 26 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center">
        <div class="h3">Track B · PostgreSQL Apache AGE (v4)</div>
        <a class="viz-pill" href="viz/ch12_age_unified.html" target="_blank" rel="noopener noreferrer">🎨 Ch.12 통합 구조 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • 단일 PostgreSQL 내 <code>demon_slayer</code> openCypher 그래프 + 관계형 임베딩 테이블<br>
        • <code>cosine_similarity(float8[], float8[])</code> In-DB SQL 함수로 별도 VectorDB 제거<br>
        • <b>기존 RDB 트랜잭션·운영 인프라 통합에 최적</b>
      </div>
      <div class="win dark" style="margin-top:16px;border-radius:12px;padding:12px">
        <div class="term" style="font-size:14px"><span class="p">$</span>python chapters/ch12_graphrag_track_b_apache_age/01_ingest_age.py</div>
      </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      const bot = card(el, { x: 100, y: 695, w: 1720, h: 255, pad: 24 });
      bot.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center">
        <div class="h3">Ch.13 · LangGraph Hybrid GraphRAG 에이전트 &amp; Self-Healing Cypher</div>
        <a class="viz-pill" href="viz/ch13_hybrid_router.html" target="_blank" rel="noopener noreferrer">🎨 Ch.13 라우팅 · Self-Healing Diff ↗</a>
      </div>
      <div class="b2" style="margin-top:12px">• 질문 의도를 <code>vector</code> / <code>graph</code> / <code>hybrid</code> / <code>abstain</code>으로 동적 분기하고, 실행 오류 시 <code>LIMIT</code>·대문자 관계 타입 등을 자가 수정(<code>01_router_and_self_healing_cypher.py</code>)</div>`;
      A(bot, 'up', 0.28, { dur: 0.4 });
    },
  });
})();
