(function () {
  const { h } = DECK;
  const { title, card, abbr , chip } = UI;

  // Ch.04 원리 & 개선 사항
    // PART 2 시작 카툰 Divider
  DECK.slide({
    id: 'p2-div',
    part: 'p2',
    chap: 'PART 2 시작 카툰',
    theme: 'ink',
    dots: true,
    title: 'PART 2 시작 · 카툰으로 보는 현장 기술 이슈',
    notes: 'Part 2 도입 카툰: 고유명사 누락 이슈 → BM25+Dense RRF 순위 융합',
    build(el, A) {
      const box = h('div', 'abs', el);
      box.style.cssText = 'left:100px;top:250px;width:1060px';
      chip(box, 'PART 2 · CARTOON INTRO', { bg: 'rgba(255,255,255,.18)', fg: '#fff' });
      h('div', 'h1', box, `실무형 VectorRAG:<br>하이브리드 검색과 한계`).style.cssText = 'margin-top:24px;color:#fff;font-size:66px;line-height:1.18';
      h('div', 'b1', box, `Ch.04 BM25+Dense RRF · Ch.05 HyDE·압축 · Ch.06 2-Hop 한계 · Ch.07 인용 검증`).style.cssText = 'margin-top:28px;color:rgba(255,255,255,.84)';
      A(box, 'up', 0, { dur: 0.5 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_02_in.jpg" alt="Part 2 도입 카툰: 고유명사 누락 이슈 → BM25+Dense RRF 순위 융합">`;
      A(capWrap, 'up', 0.16, { dur: 0.5 });
    },
  });

DECK.slide({
    id: 'ch04-principle',
    part: 'p2',
    chap: 'Ch.04 원리 · 개선',
    theme: 'paper',
    title: 'Ch.04 원리와 개선: 단일 검색 편향 → BM25 + Dense RRF 순위 융합',
    notes: 'BM25와 Dense 각각의 약점을 보완하는 RRF(Reciprocal Rank Fusion) 수식과 스케일 불변성 원리를 설명합니다.',
    build(el, A) {
      const T = title(el, 'PART 2 · CH.04 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">단일 검색 편향</span> &rarr; <span class="hl">RRF 순위 융합</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">단일 검색의 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">BM25 단독 vs Dense 단독의 상호 맹점</div>
        <div class="b2" style="margin-top:14px">
          • <b>BM25 단독:</b> 문서에 정확히 같은 단어가 없으면 점수 <code>0.0</code> (예: "춘향가" 질의에서 "가야금" 문서 #16 추락)<br><br>
          • <b>Dense 단독:</b> 고유명사·제품코드·숫자 조건에서 정밀도 저하<br><br>
          • <b>단순 점수 합산 불가:</b> BM25(0~20+)와 코사인(0~1)의 스케일이 달라 직접 더하면 왜곡 발생
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <a class="viz-pill" href="viz/ch04_rrf_bump_chart.html" target="_blank" rel="noopener noreferrer">🎨 Ch.04 시각화 링크 ↗</a>
        </div>
        <div class="h3" style="margin-top:16px">Reciprocal Rank Fusion (RRF)</div>
        <div class="b2" style="margin-top:14px">
          • <b>원리 수식:</b> <code>RRF(d) = 1/(k + rank_BM25) + 1/(k + rank_Dense)</code> (<code>k=60</code>)<br><br>
          • <b>스케일 독립성:</b> 원시 점수 대신 <b>순위(Rank)의 역수</b>를 합산해 정규화 튜닝 없이 안정적 결합<br><br>
          • <b>실측 개선:</b> <code>D15 (한국 전통 음악 “가야금”)</code>가 BM25 #16에서 Dense #2의 보정을 받아 <b>RRF #3</b>으로 도약
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });
    },
  });

  // Ch.04: BM25 vs Dense vs RRF (시각화 iframe 포함 + 링크 제공)
  DECK.slide({
    id: 'ch04-rrf',
    part: 'p2',
    chap: 'Ch.04 하이브리드 RRF',
    theme: 'white',
    title: 'Ch.04 BM25(키워드) + Dense(의미) RRF 결합 & 순위 역전 시각화',
    notes: 'Q9(판소리 춘향가)에서 BM25 #16이었던 D15(한국 전통 음악 가야금)가 Dense #2를 만나 RRF #3으로 상승하는 차이를 직접 확인합니다.',
    build(el, A) {
      const T = title(el, 'PART 2 · CHAPTER 04 HANDS-ON', 'BM25 + Dense <span class="hb">RRF 순위 역전</span> (문서명 기반 비교)', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 580, h: 740, pad: 24 });
      left.innerHTML = `<div class="h3">실측 결과 &amp; 실행 명령어</div>
        <div class="b2" style="margin-top:12px">
          <b>질의 Q9:</b> <code>판소리 춘향가 줄거리와 공연 특징</code><br>
          • <code>D9 (판소리 “춘향가”)</code> → BM25 #1, Dense #1, <b>RRF #1</b><br>
          • <code>D15 (한국 전통 음악 “가야금”)</code> → BM25 #16 &rarr; Dense #2 &rarr; <b>RRF #3</b><br>
          • <code>D30 (Multi-Hop 예시)</code> → BM25 #2 &rarr; Dense #16 &rarr; <b>RRF #4</b>
        </div>
        <div class="cmd-box" style="margin-top:16px">
          <div class="term"><span class="p">$</span>python chapters/ch04_bm25_dense_hybrid_search/03_rrf_hybrid_fusion.py
<span class="p">$</span>python chapters/ch04_bm25_dense_hybrid_search/04_visualize_demo.py</div>
        </div>
        <div class="row" style="margin-top:16px;gap:10px;flex-wrap:wrap">
          <a class="viz-pill" href="viz/ch04_rrf_bump_chart.html" target="_blank" rel="noopener noreferrer">🔗 시각화 새 창 열기 (ch04_rrf_bump_chart.html) ↗</a>
        </div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 710, y: 215, w: 1110, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch04_rrf_bump_chart.html" title="Ch.04 BM25 vs Dense vs RRF 순위 변동 시각화" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });
    },
  });

  // Ch.05 ~ Ch.07 원리 & 개선 사항
  DECK.slide({
    id: 'ch05-07-principle',
    part: 'p2',
    chap: 'Ch.05~07 원리 · 개선',
    theme: 'white',
    title: 'Ch.05~07 원리와 개선: 쿼리-문서 갭 · 2-Hop 단절 · 할루시네이션',
    notes: 'Ch.05(HyDE·압축), Ch.06(Self-Query & 멀티홉 한계), Ch.07(CoT·인용 검증)이 각각 어떤 병목을 해결하고 어디서 GraphRAG가 필요해지는지 정리합니다.',
    build(el, A) {
      const T = title(el, 'PART 2 · CH.05~07 PRINCIPLE & IMPROVEMENT', 'VectorRAG 고도화 원리와 <span class="hr">구조적 한계(Multi-Hop)</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 555, h: 720, pad: 26 });
      c1.style.cssText += ';display:flex;flex-direction:column;';
      c1.innerHTML = `<span class="chip" style="background:#DCE6FF;color:#1E4FD0;align-self:flex-start">Ch.05 · 정밀화 &amp; 압축</span>
        <div class="h3" style="margin-top:14px">짧은 질의·긴 노이즈 개선</div>
        <div class="b2" style="margin-top:12px;flex:1">
          • <b>문제:</b> 짧은 질문과 긴 정답 문서는 벡터 공간에서 거리가 멀고, 불필요한 문맥이 토큰을 낭비<br><br>
          • <b>개선 원리:</b> <b>HyDE</b>(가상 정답 문서 생성 후 임베딩) + <b>Rerank</b>(정밀 재정렬) + <b>Contextual Compression</b>(핵심 문장만 추출)
        </div>
        <div style="margin-top:auto;padding-top:16px"><a class="viz-pill" href="viz/ch05_compression_chart.html" target="_blank" rel="noopener noreferrer">🎨 Ch.05 압축 차트 링크 ↗</a></div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 685, y: 215, w: 555, h: 720, pad: 26 });
      c2.style.cssText += ';display:flex;flex-direction:column;';
      c2.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red);align-self:flex-start">Ch.06 · 구조적 한계 도출</span>
        <div class="h3" style="margin-top:14px">Self-Query와 2-Hop 단절</div>
        <div class="b2" style="margin-top:12px;flex:1">
          • <b>개선:</b> <code>Self-Query</code>로 <code>author</code>·<code>category</code> 조건을 구조화 필터로 자동 변환<br><br>
          • <b>남은 한계:</b> 1-Hop 결과의 속성으로 2-Hop 문서를 연쇄 탐색해야 하는 질의에서 단일 VectorRAG는 <b>관계 링크가 없어 단절</b> → <b>GraphRAG 도입 당위성</b>
        </div>
        <div style="margin-top:auto;padding-top:16px"><a class="viz-pill" href="viz/ch06_multihop_gap.html" target="_blank" rel="noopener noreferrer">🎨 Ch.06 멀티홉 단절 링크 ↗</a></div>`;
      A(c2, 'up', 0.16, { dur: 0.4 });

      const c3 = card(el, { x: 1270, y: 215, w: 555, h: 720, pad: 26 });
      c3.style.cssText += ';display:flex;flex-direction:column;';
      c3.innerHTML = `<span class="chip" style="background:var(--green-l);color:var(--green-d);align-self:flex-start">Ch.07 · 근거 고정 생성</span>
        <div class="h3" style="margin-top:14px">할루시네이션 억제 원리</div>
        <div class="b2" style="margin-top:12px;flex:1">
          • <b>문제:</b> 검색이 맞아도 LLM이 사전 지식으로 없는 사실을 지어냄<br><br>
          • <b>개선 원리:</b> <b>CoT</b> 단계 추론 + <b>Self-Consistency</b> 다수결 + 모든 주장 뒤 <code>[chunk_id]</code> 강제 부착 후 정규식으로 <b>유효 출처 자동 검증</b>
        </div>
        <div style="margin-top:auto;padding-top:16px"><a class="viz-pill" href="viz/ch07_citation_grounding.html" target="_blank" rel="noopener noreferrer">🎨 Ch.07 인용 검증 링크 ↗</a></div>`;
      A(c3, 'up', 0.22, { dur: 0.4 });

      abbr(el, [
        ['LLM', 'Large Language Model'],
        ['CoT', 'Chain-of-Thought'],
      ]);
    },
  });

  // Ch.05 ~ Ch.07 실습 카드 (링크 및 명령어 카드 수평 정렬 + cmd-box 오버플로우 차단)
  DECK.slide({
    id: 'ch05-07-vectorrag-advanced',
    part: 'p2',
    chap: 'Ch.05~07 실습',
    theme: 'paper',
    title: 'Ch.05~07 실습 및 실행 명령어: 압축 · 멀티홉 한계 · 인용 검증',
    notes: '각 챕터의 핵심 파이프라인 스크립트와 시각화 링크를 한 화면에서 실행·시연합니다.',
    build(el, A) {
      const T = title(el, 'PART 2 · CHAPTERS 05 ~ 07 HANDS-ON', '검색 정밀화 · <span class="hr">멀티홉 한계</span> · 근거 인용 실습', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const items = [
        [
          'Ch.05 · 쿼리 변환 & 문맥 압축',
          'HyDE 가상 문서 확장, Cross-Encoder Rerank, <code>compressed_documents.csv</code> 기반 노이즈 제거(문자 수 절감)',
          'viz/ch05_compression_chart.html',
          '🔗 Ch.05 압축 차트 ↗',
          'python chapters/ch05_query_transform_rerank_compress/03_contextual_compression.py\npython chapters/ch05_query_transform_rerank_compress/04_visualize_demo.py',
        ],
        [
          'Ch.06 · Self-Query & 멀티홉 한계',
          '<code>author</code>/<code>category</code> 필터 추출 성공 후, <b>“김민수가 쓴 문서와 같은 카테고리 다른 문서”</b> 같은 2-Hop 단절 체감',
          'viz/ch06_multihop_gap.html',
          '🔗 Ch.06 멀티홉 단절 ↗',
          'python chapters/ch06_metadata_filter_and_multihop_limits/03_multihop_failure_analysis.py\npython chapters/ch06_metadata_filter_and_multihop_limits/04_visualize_demo.py',
        ],
        [
          'Ch.07 · 프롬프트 & Citation 검증',
          'CoT · Few-shot · Self-Consistency 다수결 투표, 정규식 기반 <code>[ep3_02]</code> 근거 인용 무결성 검증',
          'viz/ch07_citation_grounding.html',
          '🔗 Ch.07 인용 하이라이트 ↗',
          'python chapters/ch07_rag_prompting_optimization/03_citation_grounding.py\npython chapters/ch07_rag_prompting_optimization/04_visualize_demo.py',
        ],
      ];

      items.forEach(([ttl, desc, link, linkTxt, cmd], i) => {
        const c = card(el, { x: 100 + i * 585, y: 215, w: 555, h: 720, pad: 24 });
        c.style.cssText += ';display:flex;flex-direction:column;';
        const termHtml = cmd.split('\n').map(line => `<span class="p">$</span>${line}`).join('\n');
        c.innerHTML = `<div class="h3">${ttl}</div>
          <div class="b2" style="margin-top:12px;flex:1">${desc}</div>
          <div style="margin-top:auto;padding-top:14px"><a class="viz-pill" href="${link}" target="_blank" rel="noopener noreferrer">${linkTxt}</a></div>
          <div class="cmd-box" style="margin-top:14px;min-height:190px">
            <div class="term">${termHtml}</div>
          </div>`;
        A(c, 'up', 0.1 + i * 0.08, { dur: 0.4 });
      });
    },
  });

  // PART 2 마무리 카툰 Wrap-up
  DECK.slide({
    id: 'p2-out',
    part: 'p2',
    chap: 'PART 2 마무리 카툰',
    theme: 'paper',
    dots: true,
    title: 'Part 2 핵심 정리 · 카툰으로 정리하는 PART 2',
    notes: 'Part 2 마무리 카툰: RRF·인용 검증 이후에도 남는 2-Hop 멀티홉 단절 체감',
    build(el, A) {
      const T = title(el, 'PART 2 · WRAP UP CARTOON', `정밀도는 극대화했지만,<br><span class='hr'>2-Hop 단절</span>은 구조적 한계`, { y: 74, w: 1060 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const box = card(el, { x: 100, y: 275, w: 1060, h: 660, pad: 34 });
      box.innerHTML = `<div class="h3">Part 2 핵심 정리</div>
        <ul style="list-style:none;margin-top:22px;font-size:26px;line-height:1.55;color:var(--fg2)">
          <li style='margin-bottom:16px'><b>1.</b> BM25 + Dense RRF로 키워드·의미 상호 맹점 해소</li><li style='margin-bottom:16px'><b>2.</b> HyDE · Rerank · 문맥 압축 + [chunk_id] 정규식 인용 검증</li><li style='margin-bottom:16px'><b>3.</b> 1-Hop 성공 vs 2-Hop 단절 → 상태 머신·GraphRAG 전환 당위성 확보</li>
        </ul>`;
      A(box, 'up', 0.14, { dur: 0.45 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_02_out.jpg" alt="Part 2 마무리 카툰: RRF·인용 검증 이후에도 남는 2-Hop 멀티홉 단절 체감">`;
      A(capWrap, 'up', 0.2, { dur: 0.5 });
    },
  });
})();
