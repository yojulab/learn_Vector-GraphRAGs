(function () {
  const { title, card, win } = UI;

  // Ch.14 & Ch.15: 4계층 EDD 검증 체계
  DECK.slide({
    id: 'ch14-15-edd',
    part: 'p5',
    chap: 'Ch.14~15 4계층 EDD',
    theme: 'paper',
    title: 'Ch.14~15 5종 Golden Set & 4계층 평가 (KG · RAG · Trajectory · Judge)',
    notes: '감으로 평가하지 않고 5종 질의(사실·필터·멀티홉·집계·답변불가)와 결정론적 가드레일·Position-Swap Judge로 정량 검증합니다.',
    build(el, A) {
      const T = title(el, 'PART 5 · CHAPTERS 14 ~ 15', '평가 주도 개발(EDD): <span class="hb">5종 Golden Set</span> &amp; <span class="hl">4계층 검증</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 440, pad: 26 });
      c1.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center">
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
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center">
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
    },
  });

  // Ch.16: v1~v4 통합 벤치마크 (레이더 + 버블 차트 iframe 포함)
  DECK.slide({
    id: 'ch16-benchmark',
    part: 'p5',
    chap: 'Ch.16 v1~v4 벤치마크',
    theme: 'white',
    title: 'Ch.16 동일 예제 정면 대결: VectorRAG(v1~v2) vs GraphRAG(v3~v4)',
    notes: '멀티홉과 집계 질의에서 v1(0.25/0.10)과 v2(0.40/0.20)가 무너지는 반면 v3 Neo4j(0.910)와 v4 Apache AGE(0.894)가 압도적 점수를 기록합니다.',
    build(el, A) {
      const T = title(el, 'PART 5 · CHAPTER 16', '동일 예제 통합 벤치마크: <span class="hr">v1~v2</span> vs <span class="hl">v3 · v4</span>', { y: 52 });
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
        <div class="win dark" style="margin-top:16px;border-radius:12px;padding:12px">
          <div class="term" style="font-size:13.5px"><span class="p">$</span>python chapters/ch16_unified_benchmark_vector_vs_graph/01_run_v1_to_v4_benchmark.py
<span class="p">$</span>python chapters/ch16_unified_benchmark_vector_vs_graph/04_visualize_demo.py</div>
        </div>
        <div style="margin-top:14px"><a class="viz-pill" href="viz/ch16_v1_to_v4_scorecard.html" target="_blank" rel="noopener noreferrer">↗ 새 창에서 스코어카드 차트 열기</a></div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 710, y: 215, w: 1110, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch16_v1_to_v4_scorecard.html" title="Ch.16 v1~v4 레이더 및 지연시간 버블 차트" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });
    },
  });
})();
