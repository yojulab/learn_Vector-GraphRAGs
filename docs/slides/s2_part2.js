(function () {
  const { title, card, win } = UI;

  // Ch.04: BM25 vs Dense vs RRF (시각화 iframe 포함)
  DECK.slide({
    id: 'ch04-rrf',
    part: 'p2',
    chap: 'Ch.04 하이브리드 RRF',
    theme: 'white',
    title: 'Ch.04 BM25(키워드) + Dense(의미) RRF 결합 & 순위 역전 시각화',
    notes: 'Q9(판소리 춘향가)에서 BM25 #16이었던 D15(한국 전통 음악 가야금)가 Dense #2를 만나 RRF #3으로 상승하는 차이를 직접 확인합니다.',
    build(el, A) {
      const T = title(el, 'PART 2 · CHAPTER 04', 'BM25 + Dense <span class="hb">RRF 순위 역전</span> (문서명 기반 비교)', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 580, h: 740, pad: 24 });
      left.innerHTML = `<div class="h3">왜 하이브리드 RRF인가?</div>
        <div class="b2" style="margin-top:12px">
          • <b>BM25:</b> 정확 키워드 일치 강점, 동의어 누락<br>
          • <b>Dense:</b> 의미·형태소 유사도 강점<br>
          • <b>RRF:</b> <code>1/(60+rank_bm25) + 1/(60+rank_dense)</code><br><br>
          <b>질의 Q9:</b> <code>판소리 춘향가 줄거리와 공연 특징</code><br>
          • <code>D9 (판소리 “춘향가”)</code> → BM25 #1, Dense #1, <b>RRF #1</b><br>
          • <code>D15 (한국 전통 음악 “가야금”)</code> → BM25 #16 &rarr; Dense #2 &rarr; <b>RRF #3</b>
        </div>
        <div class="win dark" style="margin-top:16px;border-radius:12px;padding:12px">
          <div class="term" style="font-size:14px"><span class="p">$</span>python chapters/ch04_bm25_dense_hybrid_search/03_rrf_hybrid_fusion.py
<span class="p">$</span>python chapters/ch04_bm25_dense_hybrid_search/04_visualize_demo.py</div>
        </div>
        <div style="margin-top:14px"><a class="viz-pill" href="viz/ch04_rrf_bump_chart.html" target="_blank" rel="noopener noreferrer">↗ 새 창에서 RRF 차트 열기</a></div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 710, y: 215, w: 1110, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch04_rrf_bump_chart.html" title="Ch.04 BM25 vs Dense vs RRF 순위 변동 시각화" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });
    },
  });

  // Ch.05 ~ Ch.07: VectorRAG 고도화 & 멀티홉 한계 & 프롬프트/인용
  DECK.slide({
    id: 'ch05-07-vectorrag-advanced',
    part: 'p2',
    chap: 'Ch.05~07 고도화 & 한계',
    theme: 'paper',
    title: 'Ch.05~07 HyDE · 압축, Self-Query · 멀티홉 한계, 근거 인용',
    notes: 'VectorRAG 고도화 기법(Ch.05), 2-Hop 검색 단절 확인(Ch.06), [chunk_id] 인용 검증(Ch.07)을 다룹니다.',
    build(el, A) {
      const T = title(el, 'PART 2 · CHAPTERS 05 ~ 07', '검색 정밀화 · <span class="hr">멀티홉 한계</span> · 근거 인용 검증', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const items = [
        [
          'Ch.05 · 쿼리 변환 & 문맥 압축',
          'HyDE 가상 문서 확장, Cross-Encoder Rerank, <code>compressed_documents.csv</code> 기반 노이즈 제거(문자 수 절감)',
          'viz/ch05_compression_chart.html',
          '🎨 Ch.05 압축 차트 ↗',
          'python chapters/ch05_query_transform_rerank_compress/03_contextual_compression.py',
        ],
        [
          'Ch.06 · Self-Query & 멀티홉 한계',
          '<code>author</code>/<code>category</code> 필터 추출 성공 후, <b>“김민수가 쓴 문서와 같은 카테고리 다른 문서”</b> 같은 2-Hop 단절 체감',
          'viz/ch06_multihop_gap.html',
          '🎨 Ch.06 멀티홉 단절 ↗',
          'python chapters/ch06_metadata_filter_and_multihop_limits/03_multihop_failure_analysis.py',
        ],
        [
          'Ch.07 · 프롬프트 & Citation 검증',
          'CoT · Few-shot · Self-Consistency 다수결 투표, 정규식 기반 <code>[ep3_02]</code> 근거 인용 무결성 검증',
          'viz/ch07_citation_grounding.html',
          '🎨 Ch.07 인용 하이라이트 ↗',
          'python chapters/ch07_rag_prompting_optimization/03_citation_grounding.py',
        ],
      ];

      items.forEach(([ttl, desc, link, linkTxt, cmd], i) => {
        const c = card(el, { x: 100 + i * 585, y: 215, w: 555, h: 730, pad: 26 });
        c.innerHTML = `<div class="h3">${ttl}</div>
          <div class="b2" style="margin-top:14px">${desc}</div>
          <div style="margin-top:20px"><a class="viz-pill" href="${link}" target="_blank" rel="noopener noreferrer">${linkTxt}</a></div>
          <div class="win dark" style="margin-top:24px;border-radius:12px;padding:12px">
            <div class="term" style="font-size:13.5px"><span class="p">$</span>${cmd}</div>
          </div>`;
        A(c, 'up', 0.1 + i * 0.08, { dur: 0.4 });
      });
    },
  });
})();
