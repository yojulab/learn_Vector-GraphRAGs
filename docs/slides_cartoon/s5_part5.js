(function () {
  const { h } = DECK;
  const { title, card, win, abbr , chip } = UI;

  // Ch.14~16 원리 & 개선 사항
    // PART 5 시작 카툰 Divider
  DECK.slide({
    id: 'p5-div',
    part: 'p5',
    chap: 'PART 5 시작 카툰',
    theme: 'blue',
    dots: true,
    title: 'PART 5 시작 · 카툰으로 보는 현장 기술 이슈',
    notes: 'Part 5 도입 카툰: 체감 평가 배포 위험 → 5종 Golden Set & 4계층 EDD 도입',
    build(el, A) {
      const box = h('div', 'abs', el);
      box.style.cssText = 'left:100px;top:250px;width:1060px';
      chip(box, 'PART 5 · CARTOON INTRO', { bg: 'rgba(255,255,255,.18)', fg: '#fff' });
      h('div', 'h1', box, `4계층 EDD 평가 &amp;<br>v1~v4 정면 벤치마크`).style.cssText = 'margin-top:24px;color:#fff;font-size:66px;line-height:1.18';
      h('div', 'b1', box, `Ch.14 5종 Golden Set · Ch.15 가드레일·Position-Swap Judge · Ch.16 스코어카드`).style.cssText = 'margin-top:28px;color:rgba(255,255,255,.84)';
      A(box, 'up', 0, { dur: 0.5 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_05_in.jpg" alt="Part 5 도입 카툰: 체감 평가 배포 위험 → 5종 Golden Set & 4계층 EDD 도입">`;
      A(capWrap, 'up', 0.16, { dur: 0.5 });
    },
  });

DECK.slide({
    id: 'ch14-16-principle',
    part: 'p5',
    chap: 'Ch.14~16 원리 · 개선',
    theme: 'white',
    title: 'Ch.14~16 원리와 개선: 감 기반 평가 → 4계층 EDD · Position-Swap Judge · 통합 벤치마크',
    notes: '체감 기반 튜닝과 단일 LLM Judge 편향의 한계를 5종 Golden Set, 4계층 EDD, Position-Swap Pairwise Judge, 동일 데이터셋 v1~v4 정면 벤치마크로 해결하는 원리입니다.',
    build(el, A) {
      const T = title(el, 'PART 5 · CH.14~16 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">체감 평가·편향</span> &rarr; <span class="hl">4계층 EDD &amp; v1~v4 검증</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">비정량 평가의 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">눈대중 튜닝 · 위치 편향 · 보안 사각지대</div>
        <div class="b2" style="margin-top:14px">
          • <b>체감 평가 함정:</b> 샘플 2~3개만 보고 프롬프트를 고치면 다른 유형(멀티홉·집계)에서 조용한 품질 퇴행 발생<br><br>
          • <b>LLM Judge 위치 편향:</b> A vs B 비교 시 앞쪽(Position A) 답변에 점수를 더 주는 <b>Position Bias</b> 존재<br><br>
          • <b>보안·무결성 누락:</b> 답변이 그럴듯해도 <code>DELETE</code> 쿼리 주입이나 PII 유출, 고아 노드 누적은 놓치기 쉬움
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <div class="row" style="gap:8px;flex-wrap:wrap">
            <a class="viz-pill" href="viz/ch14_edd_gauges.html" target="_blank" rel="noopener noreferrer">🎨 Ch.14 ↗</a>
            <a class="viz-pill" href="viz/ch15_judge_heatmap.html" target="_blank" rel="noopener noreferrer">🎨 Ch.15 ↗</a>
            <a class="viz-pill" href="viz/ch16_v1_to_v4_scorecard.html" target="_blank" rel="noopener noreferrer">🎨 Ch.16 ↗</a>
          </div>
        </div>
        <div class="h3" style="margin-top:16px">4계층 EDD 체계 &amp; 동일 예제 정면 벤치마크</div>
        <div class="b2" style="margin-top:14px">
          • <b>5종 Golden Set:</b> 사실·필터·멀티홉·집계·답변불가 5유형 균형 평가로 취약 영역 즉시 노출<br><br>
          • <b>결정론적 가드레일 + Position-Swap:</b> 쓰기 쿼리·PII를 정규식으로 사전 차단하고, 정방향/역방향 교차 채점으로 편향 제거<br><br>
          • <b>v1~v4 정량 입증:</b> 멀티홉·집계에서 v1(0.25/0.10) &rarr; v3 Neo4j(0.92/0.95) · v4 AGE(0.88/0.93) 도약 확인
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['PII', 'Personally Identifiable Information'],
      ]);
    },
  });

  // Ch.14 & Ch.15: 4계층 EDD 검증 체계
  DECK.slide({
    id: 'ch14-15-edd',
    part: 'p5',
    chap: 'Ch.14~15 EDD 실습',
    theme: 'paper',
    title: 'Ch.14~15 5종 Golden Set & 4계층 평가 (KG · RAG · Trajectory · Judge)',
    notes: '감으로 평가하지 않고 5종 질의(사실·필터·멀티홉·집계·답변불가)와 결정론적 가드레일·Position-Swap Judge로 정량 검증합니다.',
    build(el, A) {
      const T = title(el, 'PART 5 · CHAPTERS 14 ~ 15 HANDS-ON', '평가 주도 개발(EDD): <span class="hb">5종 Golden Set</span> &amp; <span class="hl">4계층 검증</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 440, pad: 26 });
      c1.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">Ch.14 · Golden Set &amp; Layer 1~2</div>
        <a class="viz-pill" href="viz/ch14_edd_gauges.html" target="_blank" rel="noopener noreferrer">🎨 Ch.14 지표 게이지 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • <b>5종 질의:</b> <code>factual</code> · <code>filtered</code> · <code>multihop</code> · <code>aggregation</code> · <code>unanswerable</code><br>
        • <b>Layer 1 (KG 감사):</b> 고아 노드 0건, Neo4j 26+ 인덱스 · AGE 테이블 무결성 점검<br>
        • <b>Layer 2 (RAG/Cypher):</b> Precision@K, Recall@K, Faithfulness, Cypher 구문 검증
      </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 440, pad: 26 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">Ch.15 · 가드레일 · Trajectory · Judge</div>
        <a class="viz-pill" href="viz/ch15_judge_heatmap.html" target="_blank" rel="noopener noreferrer">🎨 Ch.15 Judge 히트맵 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • <b>결정론적 가드레일:</b> <code>DELETE/CREATE/MERGE</code> 차단 + 전화번호/이메일 PII 마스킹<br>
        • <b>Layer 3 (Trajectory):</b> LangGraph 기대 라우팅 경로 일치율 측정<br>
        • <b>Layer 4 (Pairwise Judge):</b> 정방향/역방향 <b>Position Swap</b>으로 위치 편향 제거
      </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      const w = win(el, { x: 100, y: 685, w: 1720, h: 265, dark: true, title: 'Ch.14 ~ Ch.15 실행 명령어' });
      w.body.innerHTML = `<div class="term"><span class="p">$</span>python chapters/ch14_edd_golden_dataset_and_rag_metrics/01_build_golden_dataset.py
<span class="p">$</span>python chapters/ch14_edd_golden_dataset_and_rag_metrics/02_layer1_kg_index_audit.py
<span class="p">$</span>python chapters/ch15_langgraph_trajectory_and_llm_judge/01_deterministic_guardrails.py
<span class="p">$</span>python chapters/ch15_langgraph_trajectory_and_llm_judge/03_layer4_llm_as_a_judge.py</div>`;
      A(w.el, 'up', 0.28, { dur: 0.4 });

      abbr(el, [
        ['KG', 'Knowledge Graph'],
      ]);
    },
  });

  // Ch.16: v1~v4 통합 벤치마크 (레이더 + 버블 차트 iframe 포함)
  DECK.slide({
    id: 'ch16-benchmark',
    part: 'p5',
    chap: 'Ch.16 벤치마크 실습',
    theme: 'white',
    title: 'Ch.16 동일 예제 정면 대결: VectorRAG(v1~v2) vs GraphRAG(v3~v4)',
    notes: '멀티홉과 집계 질의에서 v1(0.25/0.10)과 v2(0.40/0.20)가 무너지는 반면 v3 Neo4j(0.910)와 v4 Apache AGE(0.894)가 압도적 점수를 기록합니다.',
    build(el, A) {
      const T = title(el, 'PART 5 · CHAPTER 16 HANDS-ON', '동일 예제 통합 벤치마크: <span class="hr">v1~v2</span> vs <span class="hl">v3 · v4</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 580, h: 740, pad: 22 });
      left.innerHTML = `<div class="h3">v1 ~ v4 스코어카드</div>
        <table class="tbl" style="margin-top:12px;font-size:16px">
          <thead><tr><th>버전</th><th>평균</th><th>멀티홉</th><th>집계</th></tr></thead>
          <tbody>
            <tr><td><b>v1 Baseline</b></td><td>0.430</td><td>0.25</td><td>0.10</td></tr>
            <tr><td><b>v2 CRAG</b></td><td>0.620</td><td>0.40</td><td>0.20</td></tr>
            <tr><td><b>v3 Neo4j</b></td><td class="ok"><b>0.910</b></td><td>0.92</td><td>0.95</td></tr>
            <tr><td><b>v4 AGE</b></td><td class="ok"><b>0.894</b></td><td>0.88</td><td>0.93</td></tr>
          </tbody>
        </table>
        <div class="cmd-box" style="margin-top:16px">
          <div class="term"><span class="p">$</span>python chapters/ch16_unified_benchmark_vector_vs_graph/01_run_v1_to_v4_benchmark.py
<span class="p">$</span>python chapters/ch16_unified_benchmark_vector_vs_graph/04_visualize_demo.py</div>
        </div>
        <div style="margin-top:14px"><a class="viz-pill" href="viz/ch16_v1_to_v4_scorecard.html" target="_blank" rel="noopener noreferrer">🔗 시각화 새 창 열기 (ch16_v1_to_v4_scorecard.html) ↗</a></div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 710, y: 215, w: 1110, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch16_v1_to_v4_scorecard.html" title="Ch.16 v1~v4 레이더 및 지연시간 버블 차트" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });
    },
  });

  // PART 5 마무리 카툰 Wrap-up
  DECK.slide({
    id: 'p5-out',
    part: 'p5',
    chap: 'PART 5 마무리 카툰',
    theme: 'paper',
    dots: true,
    title: 'Part 5 핵심 정리 · 카툰으로 정리하는 PART 5',
    notes: 'Part 5 마무리 카툰: v1(0.430)→v3(0.910)/v4(0.894) 정량 스코어카드 입증',
    build(el, A) {
      const T = title(el, 'PART 5 · WRAP UP CARTOON', `감이 아닌 숫자로 증명한<br><span class='hl'>GraphRAG의 압도적 도약</span>`, { y: 74, w: 1060 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const box = card(el, { x: 100, y: 275, w: 1060, h: 660, pad: 34 });
      box.innerHTML = `<div class="h3">Part 5 핵심 정리</div>
        <ul style="list-style:none;margin-top:22px;font-size:26px;line-height:1.55;color:var(--fg2)">
          <li style='margin-bottom:16px'><b>1.</b> 5종 Golden Set(사실·필터·멀티홉·집계·답변불가) 균형 검증</li><li style='margin-bottom:16px'><b>2.</b> 결정론적 쓰기/PII 가드레일 + Position-Swap 편향 제거 Judge</li><li style='margin-bottom:16px'><b>3.</b> 멀티홉·집계에서 v1(0.25/0.10) → v3 Neo4j(0.92/0.95) · v4 AGE(0.88/0.93)</li>
        </ul>`;
      A(box, 'up', 0.14, { dur: 0.45 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_05_out.svg" alt="Part 5 마무리 카툰: v1(0.430)→v3(0.910)/v4(0.894) 정량 스코어카드 입증">`;
      A(capWrap, 'up', 0.2, { dur: 0.5 });
    },
  });
})();
