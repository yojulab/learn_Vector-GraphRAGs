(function () {
  const { h } = DECK;
  const { title, card, win, abbr , chip } = UI;

  const SHEET_URL = 'https://docs.google.com/spreadsheets/d/11UWsztNUAzAsCmcY5xHck7ts5f2qiOfHCbv2g5KcCpM/edit?usp=sharing';
  const REPO_URL = 'https://github.com/yojulab/learn_Vector-GraphRAGs';
  const PAGES_URL = 'https://yojulab.github.io/learn_Vector-GraphRAGs/';

  // Ch.17~18 원리 & 개선 사항
    // PART 6 시작 카툰 Divider
  DECK.slide({
    id: 'p6-div',
    part: 'p6',
    chap: 'PART 6 시작 카툰',
    theme: 'ink',
    dots: true,
    title: 'PART 6 시작 · 카툰으로 보는 현장 기술 이슈',
    notes: 'Part 6 도입 카툰: PoC 운영 배포 시 DB 쓰기 위험 & 품질 퇴행 → CI 게이트 & Read-Only MCP',
    build(el, A) {
      const box = h('div', 'abs', el);
      box.style.cssText = 'left:100px;top:250px;width:1060px';
      chip(box, 'PART 6 · CARTOON INTRO', { bg: 'rgba(255,255,255,.18)', fg: '#fff' });
      h('div', 'h1', box, `LLMOps 관측성 &amp;<br>프로덕션 서빙 완성`).style.cssText = 'margin-top:24px;color:#fff;font-size:66px;line-height:1.18';
      h('div', 'b1', box, `Ch.17 LangFuse · CI 회귀 게이트 · Ch.18 FastAPI · Read-Only MCP · 피드백 환류`).style.cssText = 'margin-top:28px;color:rgba(255,255,255,.84)';
      A(box, 'up', 0, { dur: 0.5 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_06_in.jpg" alt="Part 6 도입 카툰: PoC 운영 배포 시 DB 쓰기 위험 & 품질 퇴행 → CI 게이트 & Read-Only MCP">`;
      A(capWrap, 'up', 0.16, { dur: 0.5 });
    },
  });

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

  
  // PART 6 마무리 카툰 Wrap-up
  DECK.slide({
    id: 'closing',
    part: 'p6',
    chap: 'PART 6 마무리 카툰',
    theme: 'night',
    dots: true,
    title: '과정 마무리 · 카툰으로 정리하는 PART 6',
    notes: 'Part 6 마무리 카툰: 닫힌 품질 순환 루프로 프로덕션 GraphRAG 아키텍트 완주',
    build(el, A) {
      const T = title(el, 'PART 6 · WRAP UP CARTOON', `벡터의 한계를 넘어<br><span class='hl'>검증 가능한 GraphRAG</span>로`, { y: 74, w: 1060 });
      A(T.t, 'up', 0, { dur: 0.4 });

      const box = card(el, { x: 100, y: 275, w: 1060, h: 660, pad: 34 });
      box.innerHTML = `<div class="h3">과정 마무리</div>
        <ul style="list-style:none;margin-top:22px;font-size:26px;line-height:1.55;color:var(--fg2)">
          <li style='margin-bottom:16px'><b>1.</b> LangFuse 트레이싱 & 품질 임계치 미달 시 CI 회귀 게이트 자동 차단</li><li style='margin-bottom:16px'><b>2.</b> FastAPI Dual-Track 서빙 + Read-Only MCP 6종 도구로 안전한 에이전트 격리</li><li style='margin-bottom:16px'><b>3.</b> 사용자 교정 답변 → feedback_candidates.jsonl → Golden Set 지속 환류</li>
        </ul>
        <div class="row" style="margin-top:28px;gap:12px;flex-wrap:wrap">
          <a class="edu-sheet-pill" href="index.html">🏠 Web PPT Home</a>
          <a class="edu-sheet-pill" href="https://github.com/yojulab/learn_Vector-GraphRAGs" target="_blank" rel="noopener noreferrer">💻 GitHub ↗</a>
          <a class="edu-sheet-pill" href="https://docs.google.com/spreadsheets/d/11UWsztNUAzAsCmcY5xHck7ts5f2qiOfHCbv2g5KcCpM/edit?usp=sharing" target="_blank" rel="noopener noreferrer">📊 교육 정보 시트 ↗</a>
        </div>`;
      A(box, 'up', 0.14, { dur: 0.45 });

      const capWrap = h('div', 'cartoon-frame', el);
      capWrap.innerHTML = `<img src="assets/cartoons/cap_06_out.jpg" alt="Part 6 마무리 카툰: 닫힌 품질 순환 루프로 프로덕션 GraphRAG 아키텍트 완주">`;
      A(capWrap, 'up', 0.2, { dur: 0.5 });
    },
  });
})();
