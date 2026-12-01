(function () {
  const { title, card, win, abbr } = UI;

  const SHEET_URL = 'https://docs.google.com/spreadsheets/d/11UWsztNUAzAsCmcY5xHck7ts5f2qiOfHCbv2g5KcCpM/edit?usp=sharing';
  const REPO_URL = 'https://github.com/yojulab/learn_Vector-GraphRAGs';
  const PAGES_URL = 'https://yojulab.github.io/learn_Vector-GraphRAGs/';

  // Ch.17~18 원리 & 개선 사항
  DECK.slide({
    id: 'ch17-18-principle',
    part: 'p6',
    chap: 'Ch.17~18 원리 · 개선',
    theme: 'white',
    title: 'Ch.17~18 원리와 개선: 일회성 PoC → CI 회귀 게이트 · Read-Only MCP · 피드백 환류 루프',
    notes: '노트북 PoC가 운영 환경에서 무너지는 이유(관측성 부재, 회귀 미차단, DB 과권한, 피드백 유실)를 LLMOps·CI 게이트·Read-Only MCP·온라인 피드백 환류로 해결합니다.',
    build(el, A) {
      const T = title(el, 'PART 6 · CH.17~18 PRINCIPLE & IMPROVEMENT', '원리와 개선: <span class="hr">일회성 PoC</span> &rarr; <span class="hl">CI 게이트 · MCP · 피드백 루프</span>', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 720, pad: 30 });
      c1.innerHTML = `<span class="chip" style="background:var(--red-l);color:var(--red)">PoC 운영 전환의 한계 (Before)</span>
        <div class="h3" style="margin-top:16px">블랙박스 장애 · 품질 퇴행 · 과권한 위험</div>
        <div class="b2" style="margin-top:14px">
          • <b>블랙박스 추론:</b> 운영 중 오답이 발생해도 어떤 검색·라우팅·Cypher 단계가 틀렸는지 추적 불가<br><br>
          • <b>무검증 배포:</b> 프롬프트나 온톨로지 수정 후 품질이 떨어져도 그대로 프로덕션에 배포<br><br>
          • <b>DB 과권한 &amp; 피드백 휘발:</b> 에이전트에 쓰기 권한 DB 노출 위험, 사용자 교정 내역이 데이터셋으로 축적되지 않음
        </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 720, pad: 30 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <span class="chip" style="background:var(--green-l);color:var(--green-d)">개선 원리 (After)</span>
          <div class="row" style="gap:8px;flex-wrap:wrap">
            <a class="viz-pill" href="viz/ch17_ci_gate_waterfall.html" target="_blank" rel="noopener noreferrer">🎨 Ch.17 ↗</a>
            <a class="viz-pill" href="viz/ch18_serving_dashboard.html" target="_blank" rel="noopener noreferrer">🎨 Ch.18 ↗</a>
          </div>
        </div>
        <div class="h3" style="margin-top:16px">닫힌 품질 순환(Closed-Loop LLMOps)</div>
        <div class="b2" style="margin-top:14px">
          • <b>LangFuse + CI 회귀 게이트:</b> Faithfulness &ge; 0.80 · Trajectory &ge; 0.85 · Read-Only 1.00 · 고아 노드 0% 미달 시 배포 자동 차단<br><br>
          • <b>FastAPI + Read-Only MCP:</b> Track A/B 통합 서빙과 6종 읽기 전용 Stdio 도구로 안전한 외부 에이전트 연동<br><br>
          • <b>온라인 피드백 환류:</b> 사용자 교정 답변을 <code>feedback_candidates.jsonl</code>로 수집해 다음 사이클 Golden Set에 자동 편입
        </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      abbr(el, [
        ['PoC', 'Proof of Concept'],
        ['LLMOps', 'Large Language Model Operations'],
        ['Stdio', 'Standard Input / Output'],
      ]);
    },
  });

  // Ch.17 & Ch.18: LLMOps · FastAPI · MCP · 피드백 루프
  DECK.slide({
    id: 'ch17-18-llmops-serving',
    part: 'p6',
    chap: 'Ch.17~18 서빙 실습',
    theme: 'paper',
    title: 'Ch.17~18 LangFuse · CI 회귀 게이트 · FastAPI · MCP GraphDB 서빙',
    notes: '품질 임계치 미달 시 배포를 막는 CI 회귀 게이트(Ch.17)와 FastAPI · MCP · 온라인 피드백 환류 루프(Ch.18)로 과정을 완성합니다.',
    build(el, A) {
      const T = title(el, 'PART 6 · CHAPTERS 17 ~ 18 HANDS-ON', 'LLMOps 관측성 · <span class="hb">CI 회귀 게이트</span> · <span class="hl">FastAPI &amp; MCP</span> 서빙', { y: 52 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const c1 = card(el, { x: 100, y: 215, w: 840, h: 430, pad: 26 });
      c1.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">Ch.17 · LangFuse &amp; CI 회귀 게이트</div>
        <a class="viz-pill" href="viz/ch17_ci_gate_waterfall.html" target="_blank" rel="noopener noreferrer">🎨 Ch.17 CI 워터폴 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • LangFuse 트레이싱 및 버전별 실험 데이터셋 비교<br>
        • <b>CI 회귀 게이트:</b> Faithfulness &ge; 0.80, Trajectory &ge; 0.85, Read-Only 1.00, 고아 노드 0%<br>
        • Playwright Headless UI E2E 자동 검증 (<code>03_e2e_playwright_verify.py</code>)
      </div>`;
      A(c1, 'up', 0.1, { dur: 0.4 });

      const c2 = card(el, { x: 980, y: 215, w: 840, h: 430, pad: 26 });
      c2.innerHTML = `<div class="row" style="justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <div class="h3">Ch.18 · FastAPI · MCP · 피드백 환류</div>
        <a class="viz-pill" href="viz/ch18_serving_dashboard.html" target="_blank" rel="noopener noreferrer">🎨 Ch.18 서빙 현황 ↗</a>
      </div>
      <div class="b2" style="margin-top:14px">
        • <b>FastAPI 서버:</b> Track A(Neo4j) / Track B(Apache AGE) 통합 API<br>
        • <b>MCP GraphDB 서버:</b> <code>check_all_dbs_status</code> 등 Read-Only Stdio 도구 6종<br>
        • <b>피드백 루프:</b> 사용자 교정 답변을 <code>datas/eval/feedback_candidates.jsonl</code>로 환류
      </div>`;
      A(c2, 'up', 0.18, { dur: 0.4 });

      const w = win(el, { x: 100, y: 675, w: 1720, h: 275, dark: true, title: 'Ch.17 ~ Ch.18 실행 & 마무리 리소스' });
      w.body.innerHTML = `<div class="term"><span class="p">$</span>python chapters/ch17_langfuse_observability_and_ci_regression/02_ci_regression_gate.py
<span class="p">$</span>python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/02_mcp_graphdb_server.py --test
<span class="o"># GitHub: ${REPO_URL} | Web PPT: ${PAGES_URL} | 시트: ${SHEET_URL}</span></div>`;
      A(w.el, 'up', 0.28, { dur: 0.4 });

      abbr(el, [
        ['E2E', 'End-to-End'],
        ['UI', 'User Interface'],
        ['JSONL', 'JSON Lines'],
      ]);
    },
  });

  // Closing Slide
  DECK.slide({
    id: 'closing',
    part: 'p6',
    chap: '과정 마무리',
    theme: 'night',
    dots: true,
    title: '과정 요약 & 교육 리소스 안내',
    notes: 'Home(index.html), GitHub 저장소, Google Sheets 교육 정보 시트 및 18개 시각화 갤러리 링크를 정리한 마무리 페이지입니다.',
    build(el, A) {
      const T = title(el, 'WRAP UP & NEXT STEPS', '벡터의 한계를 넘어 <span class="hl">검증 가능한 GraphRAG</span> 아키텍트로', { y: 80 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const box = card(el, { x: 100, y: 260, w: 1720, h: 520, pad: 40 });
      box.innerHTML = `<div class="h3">오늘 배운 4대 핵심 무기</div>
        <div class="b1" style="margin-top:20px;line-height:1.75">
          1. <b>.env.local + BaseAIProvider:</b> 코드 수정 없이 OpenAI · Ollama · Claude · Gemini 즉시 전환<br>
          2. <b>Dual-Track GraphRAG:</b> 인프라 상황에 따라 Neo4j(v3) 또는 Apache AGE(v4) 유연 선택<br>
          3. <b>4계층 EDD 검증:</b> KG 무결성 · RAG/Cypher 지표 · Trajectory · Position-Swap Judge<br>
          4. <b>18개 챕터 시각화:</b> 터미널 Rich 표 + 인터랙티브 HTML(<code>datas/viz/</code>)로 즉각 시연
        </div>
        <div class="row" style="margin-top:34px;gap:14px;flex-wrap:wrap">
          <a class="edu-sheet-pill" href="index.html">🏠 Web PPT Home으로 돌아가기</a>
          <a class="edu-sheet-pill" href="${REPO_URL}" target="_blank" rel="noopener noreferrer">💻 GitHub 저장소 ↗</a>
          <a class="edu-sheet-pill" href="${SHEET_URL}" target="_blank" rel="noopener noreferrer">📊 교육 관련 정보 시트 ↗</a>
          <a class="edu-sheet-pill" href="viz/ch16_v1_to_v4_scorecard.html" target="_blank" rel="noopener noreferrer">📊 v1~v4 스코어카드 차트 ↗</a>
        </div>`;
      A(box, 'up', 0.14, { dur: 0.45 });
    },
  });
})();
