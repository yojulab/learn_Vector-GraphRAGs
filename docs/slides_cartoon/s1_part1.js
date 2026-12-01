(function () {
  const { h } = DECK;
  const { title, card, win, abbr , chip } = UI;

  // Ch.01: 환경 구성 & Any-AI
    // PART 1 시작 카툰 Divider
  DECK.slide({
    id: 'p1-div',
    part: 'p1',
    chap: 'PART 1 시작 카툰',
    theme: 'blue',
    dots: true,
    title: 'PART 1 시작 · 카툰으로 보는 현장 기술 이슈',
    notes: 'Part 1 도입 카툰: 고정 60자 청킹 단절 문제 → 의미 공간과 문장 경계 청킹',
    build(el, A) {
      const box = h('div', 'abs', el);
      box.style.cssText = 'left:100px;top:250px;width:1060px';
      chip(box, 'PART 1 · CARTOON INTRO', { bg: 'rgba(255,255,255,.18)', fg: '#fff' });
      h('div', 'h1', box, `벡터화와 인덱싱:<br>의미 공간의 첫 단추`).style.cssText = 'margin-top:24px;color:#fff;font-size:66px;line-height:1.18';
      h('div', 'b1', box, `Ch.01 Docker·Any-AI · Ch.02 3D 문장 벡터화 · Ch.03 4종 청킹 &amp; HNSW`).style.cssText = 'margin-top:28px;color:rgba(255,255,255,.84)';
      A(box, 'up', 0, { dur: 0.5 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_01_in.jpg" alt="Part 1 도입 카툰: 고정 60자 청킹 단절 문제 → 의미 공간과 문장 경계 청킹">`;
      A(capWrap, 'up', 0.16, { dur: 0.5 });
    },
  });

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
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">BaseAIProvider 상속 구조</div>
        <a class="viz-pill" href="viz/ch01_stack_matrix.html" target="_blank" rel="noopener noreferrer">🎨 Ch.01 시각화 링크 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">• <code>OpenAICompatibleProvider</code> (Ollama / OpenAI / vLLM)<br>
      • <code>AnthropicProvider</code> (Claude Messages API)<br>
      • <code>GeminiProvider</code> (Google Gemini API)<br>
      • <code>OfflineFallbackProvider</code> (오프라인·CI 결정론적 폴백)<br><br>
      <b>개선 핵심:</b> <code>.env.local</code>에서 AI 회사·API Key·모델만 바꾸면 전 챕터 코드 수정 0줄로 전환</div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      const w = win(el, { x: 100, y: 665, w: 1720, h: 285, dark: true, title: 'Ch.01 실행 & 검증 명령어' });
      w.body.innerHTML = `<div class="term"><span class="p">$</span>python chapters/ch01_env_and_rag_architecture/01_check_env.py
<span class="p">$</span>python chapters/ch01_env_and_rag_architecture/02_healthcheck_stack.py
<span class="p">$</span>python chapters/ch01_env_and_rag_architecture/04_visualize_demo.py   <span class="o"># → datas/viz/ch01_stack_matrix.html 생성</span></div>`;
      A(w.el, 'up', 0.28, { dur: 0.4 });

      abbr(el, [
        ['APOC', 'Awesome Procedures on Cypher'],
        ['vLLM', 'Virtual Large Language Model'],
        ['API', 'Application Programming Interface'],
      ]);
    },
  });

  // Ch.02 원리 & 개선 사항
  DECK.slide({
    id: 'ch02-principle',
    part: 'p1',
    chap: 'Ch.02 원리 · 개선',
    theme: 'paper',
    title: 'Ch.02 원리와 개선: One-Hot 직교 한계 → 밀집 문장 임베딩',
    notes: '단어 매칭의 한계(One-Hot 직교성)를 밀집 임베딩과 코사인 유사도로 어떻게 개선하는지 원리를 설명합니다.',
    build(el, A) {
      const T = title(el, 'PART 1 · CH.02 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">One-Hot 직교 한계</span> &rarr; <span class="hl">밀집 의미 공간</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">기존 방식의 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">One-Hot · 단순 문자열 일치의 맹점</div>
        <div class="b2" style="margin-top:14px">
          • <b>직교성(Orthogonality):</b> <code>탄지로</code>와 <code>네즈코</code>의 내적이 항상 <code>0</code> → 의미적 유사도 측정 불가<br><br>
          • <b>고차원 희소성:</b> 어휘 수(V)만큼 차원이 폭증하며 대부분 0으로 채워짐<br><br>
          • <b>동의어 누락:</b> "물의 호흡"과 "수호흡"을 전혀 다른 단어로 취급
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <a class="viz-pill" href="viz/ch02_3d_vector_space.html" target="_blank" rel="noopener noreferrer">🎨 Ch.02 3D 시각화 링크 ↗</a>
        </div>
        <div class="h3" style="margin-top:16px">Sentence Embedding &amp; 코사인 유사도</div>
        <div class="b2" style="margin-top:14px">
          • <b>밀집 투영(Dense Vector):</b> 문맥을 공유하는 단어·문장을 <code>1024</code>차원 연속 공간의 가까운 좌표로 매핑<br><br>
          • <b>코사인 유사도 원리:</b> 문서 길이(크기)와 무관하게 방향 각도 <code>cos(&theta;) = (A·B) / (||A|| ||B||)</code>로 의미 거리 계산<br><br>
          • <b>PCA 3D 시각화:</b> 인간 군집 vs 혈귀 군집이 공간상에서 자연스럽게 분리됨을 직관 확인
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['PCA', 'Principal Component Analysis'],
      ]);
    },
  });

  // Ch.02: 3D 시각화 iframe 포함 + 링크 제공
  DECK.slide({
    id: 'ch02-vectorization',
    part: 'p1',
    chap: 'Ch.02 3D 시각화',
    theme: 'white',
    title: 'Ch.02 단어·문장 벡터화 실습 & 3D 의미 공간 시각화',
    notes: '우측 3D Plotly 산점도에서 인간 vs 혈귀 군집을 직접 회전하며 확인하고, 새 창 링크로 전체 화면 시연도 가능합니다.',
    build(el, A) {
      const T = title(el, 'PART 1 · CHAPTER 02 HANDS-ON', '3D 의미 공간 <span class="hb">(인간 vs 혈귀 군집)</span> 인터랙티브 시연', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const left = card(el, { x: 100, y: 215, w: 620, h: 740, pad: 24 });
      left.innerHTML = `<div class="h3">실습 포인트 &amp; 링크</div>
        <div class="b2" style="margin-top:12px">
          • <code>01_word_to_sentence_embedding.py</code>: One-Hot → Mean Pooling<br>
          • <code>02_similarity_metrics_calc.py</code>: Cosine · Dot · L2 거리 직접 계산<br>
          • <code>04_visualize_demo.py</code>: PCA 3D 인터랙티브 산점도 생성
        </div>
        <div class="cmd-box" style="margin-top:16px">
          <div class="term"><span class="p">$</span>python chapters/ch02_word_sentence_vectorization/01_word_to_sentence_embedding.py
<span class="p">$</span>python chapters/ch02_word_sentence_vectorization/02_similarity_metrics_calc.py
<span class="p">$</span>python chapters/ch02_word_sentence_vectorization/04_visualize_demo.py</div>
        </div>
        <div class="row" style="margin-top:16px;gap:10px;flex-wrap:wrap">
          <a class="viz-pill" href="viz/ch02_3d_vector_space.html" target="_blank" rel="noopener noreferrer">🔗 시각화 새 창 열기 (ch02_3d_vector_space.html) ↗</a>
        </div>`;
      A(left, 'up', 0.1, { dur: 0.4 });

      const right = card(el, { x: 750, y: 215, w: 1070, h: 740, pad: 14 });
      right.innerHTML = `<iframe class="viz-frame" src="viz/ch02_3d_vector_space.html" title="Ch.02 3D 의미 벡터 공간 Plotly 시각화" loading="lazy"></iframe>`;
      A(right, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['L2', 'Euclidean Distance (L2 Norm)'],
      ]);
    },
  });

  // Ch.03 원리 & 개선 사항
  DECK.slide({
    id: 'ch03-principle',
    part: 'p1',
    chap: 'Ch.03 원리 · 개선',
    theme: 'white',
    title: 'Ch.03 원리와 개선: 문맥 절단 청킹 → 4종 전략 & HNSW 인덱스',
    notes: '청킹 경계 설정이 검색 리콜에 미치는 영향과 Brute-Force KNN 대비 HNSW 근사 탐색의 원리를 비교합니다.',
    build(el, A) {
      const T = title(el, 'PART 1 · CH.03 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">고정 절단·전수 탐색</span> &rarr; <span class="hl">문장 경계·HNSW</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">기존 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">무작위 절단과 선형 탐색(KNN)의 병목</div>
        <div class="b2" style="margin-top:14px">
          • <b>Overlap=0 고정 분할:</b> 핵심 주어와 서술어가 서로 다른 청크로 잘려 검색 실패<br><br>
          • <b>과대 청크:</b> 무관한 문맥이 섞여 임베딩 벡터가 희석(Dilution)<br><br>
          • <b>Exact KNN:</b> 문서 수 $N$에 비례하는 $O(N)$ 연산으로 대규모 코퍼스에서 지연 급증
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <a class="viz-pill" href="viz/ch03_chunk_boundaries.html" target="_blank" rel="noopener noreferrer">🎨 Ch.03 시각화 링크 ↗</a>
        </div>
        <div class="h3" style="margin-top:16px">Recursive 문장 경계 보존 &amp; HNSW 다층 그래프</div>
        <div class="b2" style="margin-top:14px">
          • <b>4종 전략 체계화:</b> <code>60/0</code>(단절 확인) → <code>80/15</code> → <code>150/30</code> → <code>120/20(구분자 . ! ? 우선)</code><br><br>
          • <b>HNSW (Hierarchical Navigable Small World):</b> 상위 계층에서 성큼 이동하고 하위 계층에서 정밀 탐색하여 $O(\log N)$ 고속 검색 달성<br><br>
          • <b>PostgreSQL 통합:</b> 별도 VectorDB 없이 <code>pgvector</code> / 관계형 테이블과 함께 운영
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['KNN', 'K-Nearest Neighbors'],
        ['HNSW', 'Hierarchical Navigable Small World'],
      ]);
    },
  });

  // Ch.03: 4종 청킹 실측 비교 & 실행 명령어
  DECK.slide({
    id: 'ch03-chunking',
    part: 'p1',
    chap: 'Ch.03 4종 청킹 실습',
    theme: 'paper',
    title: 'Ch.03 4종 청킹 전략 경계 비교 & KNN/HNSW · pgvector',
    notes: '고정 미세(60/0)부터 문장 경계 보존(120/20)까지 4종 전략의 청크 수·평균 길이·문맥 단절을 비교합니다.',
    build(el, A) {
      const T = title(el, 'PART 1 · CHAPTER 03 HANDS-ON', '4종 청킹 전략 실측 비교 &amp; <span class="hb">KNN · HNSW · pgvector</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 1720, h: 430, pad: 26 });
      c1.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3"><code>datas/raw/documents.csv</code> 대상 4종 청킹 전략 실측 결과</div>
        <a class="viz-pill" href="viz/ch03_chunk_boundaries.html" target="_blank" rel="noopener noreferrer">🔗 Ch.03 청크 경계 하이라이트 HTML 열기 ↗</a>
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

      abbr(el, [
        ['ANN', 'Approximate Nearest Neighbor'],
        ['CSV', 'Comma-Separated Values'],
      ]);
    },
  });

  // PART 1 마무리 카툰 Wrap-up
  DECK.slide({
    id: 'p1-out',
    part: 'p1',
    chap: 'PART 1 마무리 카툰',
    theme: 'paper',
    dots: true,
    title: 'Part 1 핵심 정리 · 카툰으로 정리하는 PART 1',
    notes: 'Part 1 마무리 카툰: 3D 군집 & HNSW 속도 확인 후 고유명사 검색 과제 도출',
    build(el, A) {
      const T = title(el, 'PART 1 · WRAP UP CARTOON', `의미 좌표와 문장 경계 청킹으로<br><span class='hl'>RAG 인덱싱 기초</span> 완성`, { y: 74, w: 1060 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const box = card(el, { x: 100, y: 275, w: 1060, h: 660, pad: 34 });
      box.innerHTML = `<div class="h3">Part 1 핵심 정리</div>
        <ul style="list-style:none;margin-top:22px;font-size:26px;line-height:1.55;color:var(--fg2)">
          <li style='margin-bottom:16px'><b>1.</b> Any-AI(.env.local)로 코드 수정 없이 모델 교체</li><li style='margin-bottom:16px'><b>2.</b> PCA 3D 공간에서 인간·혈귀 의미 군집 직관 확인</li><li style='margin-bottom:16px'><b>3.</b> 4종 청킹(60/0 → 120/20)과 HNSW O(log N) 탐색 검증</li>
        </ul>`;
      A(box, 'up', 0.14, { dur: 0.45 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_01_out.jpg" alt="Part 1 마무리 카툰: 3D 군집 & HNSW 속도 확인 후 고유명사 검색 과제 도출">`;
      A(capWrap, 'up', 0.2, { dur: 0.5 });
    },
  });
})();
