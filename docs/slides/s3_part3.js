(function () {
  const { title, card, win, abbr } = UI;

  // Ch.08~09 원리 & 개선 사항
  DECK.slide({
    id: 'ch08-09-principle',
    part: 'p3',
    chap: 'Ch.08~09 원리 · 개선',
    theme: 'white',
    title: 'Ch.08~09 원리와 개선: 정적 LCEL 체인 → LangGraph 상태 머신 & CRAG',
    notes: '단방향 체인이 검색 실패를 복구하지 못하는 문제를 LangGraph 조건부 분기·Checkpointer·CRAG(v2)로 개선하는 원리입니다.',
    build(el, A) {
      const T = title(el, 'PART 3 · CH.08~09 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">정적 LCEL·v1</span> &rarr; <span class="hl">LangGraph·CRAG(v2)</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">정적 체인 &amp; v1 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">단방향 파이프라인의 자기 수정 불가</div>
        <div class="b2" style="margin-top:14px">
          • <b>LCEL 한계:</b> <code>Retrieve &rarr; Generate</code> 직선 흐름이라 관련 없는 청크가 뽑혀도 그대로 오답 생성<br><br>
          • <b>v1 Baseline 실측 오류:</b> <code>"1화 탄지로"</code> 질의 시 에피소드 조건을 무시하고 단순 키워드 빈도가 높은 <b>11화 츠즈미 저택</b> 반환<br><br>
          • <b>상태 단절:</b> 멀티턴 대화 맥락을 스레드 단위로 보존하기 어려움
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <div class="row" style="gap:8px;flex-wrap:wrap">
            <a class="viz-pill" href="viz/ch08_langgraph_flow.html" target="_blank" rel="noopener noreferrer">🎨 Ch.08 ↗</a>
            <a class="viz-pill" href="viz/ch09_v1_vs_v2.html" target="_blank" rel="noopener noreferrer">🎨 Ch.09 ↗</a>
          </div>
        </div>
        <div class="h3" style="margin-top:16px">StateGraph 순환 루프 &amp; Corrective RAG</div>
        <div class="b2" style="margin-top:14px">
          • <b>StateGraph + Conditional Edge:</b> <code>grade_documents</code> 노드가 적합성을 판정하고, 부족 시 <code>rewrite_query &rarr; retrieve</code> 루프 실행<br><br>
          • <b>Checkpointer (<code>MemorySaver</code>):</b> <code>thread_id</code>별 상태 스냅샷 자동 저장<br><br>
          • <b>v2 Metadata+CRAG 개선:</b> <code>"1화"</code> 필터 자동 추출 → <b>1화 잔혹</b> 정확 검색 및 한글 요약 출력
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['LCEL', 'LangChain Expression Language'],
      ]);
    },
  });

  // Ch.08: LangGraph 핵심 패턴 실습
  DECK.slide({
    id: 'ch08-langgraph',
    part: 'p3',
    chap: 'Ch.08 LangGraph 실습',
    theme: 'paper',
    title: 'Ch.08 LangGraph StateGraph · 조건부 루프 · Checkpointer',
    notes: '정적 LCEL 체인을 StateGraph 상태 머신으로 전환하고 MemorySaver로 멀티턴 상태를 유지합니다.',
    build(el, A) {
      const T = title(el, 'PART 3 · CHAPTER 08 HANDS-ON', '정적 체인에서 <span class="hb">LangGraph 상태 머신</span>으로', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 430, pad: 28 });
      c1.innerHTML = `<div class="h3">3대 코어 패턴</div>
        <div class="b2" style="margin-top:16px">
          1. <b>TypedDict State + Node + Edge:</b> 상태 스키마 중심 데이터 흐름<br><br>
          2. <b>Conditional Edge 순환 루프:</b> 검색 실패 시 <code>rewrite &rarr; retrieve</code> 자동 재시도 (<code>max_attempts</code> 가드)<br><br>
          3. <b>Checkpointer (<code>MemorySaver</code>):</b> <code>thread_id</code> 기준 대화 이력 누적·복원
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 430, pad: 28 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <div class="h3">실행 결과 미리보기</div>
          <a class="viz-pill" href="viz/ch08_langgraph_flow.html" target="_blank" rel="noopener noreferrer">🔗 Ch.08 draw_mermaid() 그래프 열기 ↗</a>
        </div>
        <div class="cmd-box" style="margin-top:16px">
          <div class="term">Final State: {
  'query': '탄지로의 스승 우로코다키의 또 다른 제자는?',
  'route': 'graph',
  'attempts': 1,
  'context_found': True
}
Turn 1 count: 2  |  Turn 2 count: 4</div>
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      const w = win(el, { x: 100, y: 670, w: 1720, h: 280, dark: true, title: 'Ch.08 실행 명령어' });
      w.body.innerHTML = `<div class="term"><span class="p">$</span>python chapters/ch08_langgraph_core_patterns/01_state_node_edge.py
<span class="p">$</span>python chapters/ch08_langgraph_core_patterns/02_conditional_routing_loop.py
<span class="p">$</span>python chapters/ch08_langgraph_core_patterns/03_checkpointer_memory.py
<span class="p">$</span>python chapters/ch08_langgraph_core_patterns/04_visualize_demo.py   <span class="o"># → ch08_langgraph_flow.html</span></div>`;
      A(w.el, 'up', 0.28, { dur: 0.4 });
    },
  });

  // Ch.09: VectorRAG v1 vs v2 (한글 비교 iframe 포함 + 링크 제공)
  DECK.slide({
    id: 'ch09-v1-v2',
    part: 'p3',
    chap: 'Ch.09 기준선 v1~v2',
    theme: 'white',
    title: 'Ch.09 동일 예제 기반 VectorRAG v1 vs v2 (Metadata + CRAG)',
    notes: '동일한 26개 에피소드(58개 청크)에서 "1화 탄지로" 질의 시 v1은 11화로 오검색하지만 v2는 1화 메타데이터 필터로 정확히 검색합니다.',
    build(el, A) {
      const T = title(el, 'PART 3 · CHAPTER 09 HANDS-ON', '동일 예제 기준선: <span class="hr">v1 Baseline</span> vs <span class="hl">v2 Metadata+CRAG</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 620, h: 740, pad: 24 });
      left.innerHTML = `<div class="h3">데이터 연계 &amp; 한글 비교 포인트</div>
        <div class="b2" style="margin-top:12px">
          • <code>raw_data_v3.json</code> (26화 &rarr; 58 청크, 한글 제목·요약 매핑)<br>
          • <b>v1 Baseline:</b> <code>"1화 탄지로"</code> &rarr; <b>11화 츠즈미 저택</b> 오검색<br>
          • <b>v2 CRAG:</b> <code>필터=1화</code> 추출 &rarr; <b>1화 잔혹</b> 정확 검색
        </div>
        <div class="cmd-box" style="margin-top:16px">
          <div class="term"><span class="p">$</span>python chapters/ch09_langgraph_agentic_vectorrag/01_prepare_unified_data.py
<span class="p">$</span>python chapters/ch09_langgraph_agentic_vectorrag/02_vectorrag_v1_baseline.py
<span class="p">$</span>python chapters/ch09_langgraph_agentic_vectorrag/03_vectorrag_v2_metadata_crag.py
<span class="p">$</span>python chapters/ch09_langgraph_agentic_vectorrag/04_visualize_demo.py</div>
        </div>
        <div class="row" style="margin-top:16px;gap:10px;flex-wrap:wrap">
          <a class="viz-pill" href="viz/ch09_v1_vs_v2.html" target="_blank" rel="noopener noreferrer">🔗 시각화 새 창 열기 (ch09_v1_vs_v2.html) ↗</a>
        </div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 750, y: 215, w: 1070, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch09_v1_vs_v2.html" title="Ch.09 VectorRAG v1 vs v2 한글 비교" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['JSON', 'JavaScript Object Notation'],
      ]);
    },
  });
})();
