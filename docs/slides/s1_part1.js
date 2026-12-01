(function () {
  const { title, card, win } = UI;

  // Ch.01: 환경 구성 & Any-AI
  DECK.slide({
    id: 'ch01-env',
    part: 'p1',
    chap: 'Ch.01 환경·아키텍처',
    theme: 'paper',
    title: 'Ch.01 프로파일 기반 Docker 스택 & .env.local Any-AI 설정',
    notes: '16GB RAM PC를 고려한 Docker Compose profiles 전략과 BaseAIProvider 상속 구조입니다.',
    build(el, A) {
      const T = title(el, 'PART 1 · CHAPTER 01', 'Docker 프로파일 스택 &amp; <span class="hb">.env.local Any-AI</span> 인터페이스', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 420, pad: 28 });
      c1.innerHTML = `<div class="h3">Docker Compose 프로파일 전략</div>
        <table class="tbl" style="margin-top:14px">
          <thead><tr><th>프로파일</th><th>서비스</th><th>적용 챕터</th></tr></thead>
          <tbody>
            <tr><td><code>core</code></td><td>PostgreSQL + Apache AGE</td><td>Ch.01~09, 12, 13</td></tr>
            <tr><td><code>neo4j</code></td><td>Neo4j 5 + APOC</td><td>Ch.11, 13, 14, 18</td></tr>
            <tr><td><code>obs</code></td><td>LangFuse v2</td><td>Ch.17 관측성</td></tr>
            <tr><td><code>app</code></td><td>Python 3.12 (git clone)</td><td>전 챕터 (볼륨·포트 無)</td></tr>
          </tbody>
        </table>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 420, pad: 28 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center">
        <div class="h3">BaseAIProvider 상속 구조</div>
        <a class="viz-pill" href="viz/ch01_stack_matrix.html" target="_blank" rel="noopener noreferrer">🎨 Ch.01 시각화 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">• <code>OpenAICompatibleProvider</code> (Ollama / OpenAI / vLLM)<br>
      • <code>AnthropicProvider</code> (Claude Messages API)<br>
      • <code>GeminiProvider</code> (Google Gemini API)<br>
      • <code>OfflineFallbackProvider</code> (오프라인·CI 결정론적 폴백)<br><br>
      <b>핵심:</b> <code>.env.local</code>에서 회사·API Key·모델만 바꾸면 코드 수정 0줄로 전환</div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      const w = win(el, { x: 100, y: 665, w: 1720, h: 285, dark: true, title: 'Ch.01 실행 & 검증 명령어' });
      w.body.innerHTML = `<div class="term"><span class="p">$</span>python chapters/ch01_env_and_rag_architecture/01_check_env.py
<span class="p">$</span>python chapters/ch01_env_and_rag_architecture/02_healthcheck_stack.py
<span class="p">$</span>python chapters/ch01_env_and_rag_architecture/04_visualize_demo.py   <span class="o"># → datas/viz/ch01_stack_matrix.html 생성</span></div>`;
      A(w.el, 'up', 0.28, { dur: 0.4 });
    },
  });

  // Ch.02: 단어·문장 벡터화 + 3D 시각화 iframe 포함
  DECK.slide({
    id: 'ch02-vectorization',
    part: 'p1',
    chap: 'Ch.02 텍스트 벡터화',
    theme: 'white',
    title: 'Ch.02 단어·문장 벡터화 원리 & 3D 의미 공간 시각화',
    notes: '좌측에서 One-Hot→Mean Pooling→코사인 유사도 원리를 익히고, 우측 3D Plotly 산점도에서 인간 vs 혈귀 군집을 직접 회전하며 확인합니다.',
    build(el, A) {
      const T = title(el, 'PART 1 · CHAPTER 02', 'One-Hot에서 <span class="hb">3D 의미 공간</span>(인간 vs 혈귀 군집)까지', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 620, h: 740, pad: 26 });
      left.innerHTML = `<div class="h3">핵심 개념 &amp; 유사도 지표</div>
        <div class="b2" style="margin-top:14px">
          • <b>One-Hot:</b> 직교(내적=0), 의미 거리 계산 불가<br>
          • <b>Sentence Embedding:</b> 토큰 벡터 Mean Pooling으로 문맥 함축<br>
          • <b>Cosine Similarity:</b> 벡터 방향(각도 &theta;) 측정<br>
          • <b>PCA 3D 투영:</b> 고차원 임베딩의 군집 분포 확인
        </div>
        <div class="win dark" style="margin-top:20px;border-radius:12px;padding:14px">
          <div class="term" style="font-size:15px"><span class="p">$</span>python chapters/ch02_word_sentence_vectorization/01_word_to_sentence_embedding.py
<span class="p">$</span>python chapters/ch02_word_sentence_vectorization/02_similarity_metrics_calc.py
<span class="p">$</span>python chapters/ch02_word_sentence_vectorization/04_visualize_demo.py</div>
        </div>
        <div style="margin-top:18px"><a class="viz-pill" href="viz/ch02_3d_vector_space.html" target="_blank" rel="noopener noreferrer">↗ 새 창에서 3D 그래프 크게 보기</a></div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 750, y: 215, w: 1070, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch02_3d_vector_space.html" title="Ch.02 3D 의미 벡터 공간 Plotly 시각화" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });
    },
  });

  // Ch.03: 4종 청킹 전략 경계 비교 + pgvector
  DECK.slide({
    id: 'ch03-chunking',
    part: 'p1',
    chap: 'Ch.03 청킹 & 인덱스',
    theme: 'paper',
    title: 'Ch.03 4종 청킹 전략 경계 비교 & KNN/HNSW · pgvector',
    notes: '고정 미세(60/0)부터 문장 경계 보존(120/20)까지 4종 전략의 청크 수·평균 길이·문맥 단절을 비교합니다.',
    build(el, A) {
      const T = title(el, 'PART 1 · CHAPTER 03', '4종 청킹 전략 비교 &amp; <span class="hb">KNN · HNSW · pgvector</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 1720, h: 430, pad: 26 });
      c1.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center">
        <div class="h3"><code>datas/raw/documents.csv</code> 대상 4종 청킹 전략 실측 비교</div>
        <a class="viz-pill" href="viz/ch03_chunk_boundaries.html" target="_blank" rel="noopener noreferrer">🎨 Ch.03 청크 경계 하이라이트 HTML 열기 ↗</a>
      </div>
      <table class="tbl" style="margin-top:16px">
        <thead><tr><th>청킹 전략</th><th>chunk_size / overlap</th><th>전체 청크 수</th><th>평균 길이</th><th>특징</th></tr></thead>
        <tbody>
          <tr><td><b>1. 고정 미세 (No Overlap)</b></td><td>60 / 0</td><td>121 chunks</td><td>50.4 자</td><td>오버랩 0 → 문맥 단절 체감</td></tr>
          <tr><td><b>2. 소형 슬라이딩</b></td><td>80 / 15</td><td>103 chunks</td><td>68.1 자</td><td>경계 일부 복원, 청크 수 증가</td></tr>
          <tr><td><b>3. 중형 균형</b></td><td>150 / 30</td><td>61 chunks</td><td>115.0 자</td><td>검색 노이즈·토큰 균형</td></tr>
          <tr><td><b>4. 문장 경계 보존</b></td><td>120 / 20 (<code>. ! ?</code> 우선)</td><td>84 chunks</td><td>74.6 자</td><td>문장·의미 단위 절단 최소화</td></tr>
        </tbody>
      </table>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const w = win(el, { x: 100, y: 670, w: 1720, h: 280, dark: true, title: 'Ch.03 실행 명령어' });
      w.body.innerHTML = `<div class="term"><span class="p">$</span>python chapters/ch03_chunking_and_vector_indexing/01_chunking_strategies.py
<span class="p">$</span>python chapters/ch03_chunking_and_vector_indexing/02_knn_ann_hnsw_lab.py
<span class="p">$</span>python chapters/ch03_chunking_and_vector_indexing/03_vector_index_pinecone_pgvector.py
<span class="p">$</span>python chapters/ch03_chunking_and_vector_indexing/04_visualize_demo.py   <span class="o"># → ch03_chunk_boundaries.html</span></div>`;
      A(w.el, 'up', 0.22, { dur: 0.4 });
    },
  });
})();
