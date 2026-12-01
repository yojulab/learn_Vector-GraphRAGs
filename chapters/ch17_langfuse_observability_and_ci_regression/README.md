# Ch.17 LangFuse 관측성 · CI 품질 회귀 게이트 · Playwright E2E (`chapters/ch17_langfuse_observability_and_ci_regression`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_langfuse_dataset_experiment.py`로 LangFuse 실험 데이터셋과 버전별 Span 트레이싱을 연동한다.
- **학습 목표 2**: `02_ci_regression_gate.py`(`evaluate_release_gate`)로 Faithfulness ≥ 0.80, Trajectory ≥ 0.85, Read-Only 1.00, 고아 노드 0% 미달 시 배포를 차단한다.
- **학습 목표 3**: `03_e2e_playwright_verify.py`로 스크래퍼 · 웹 UI · DB 스키마 무결성을 Headless 브라우저로 자동 검증한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 6 · LLMOps · FastAPI · MCP 서빙 (Ch.17~18)** | `chapters/ch17_langfuse_observability_and_ci_regression/` | LangFuse 트레이싱, 배포 차단형 CI 품질 회귀 게이트, Playwright Headless E2E 검증 구축 | `LLMOps · CI Gate · E2E` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    LF["01_langfuse_dataset_experiment.py (Trace/Span)"] --> GATE{"02_ci_regression_gate.py: evaluate_release_gate()"}
    E2E["03_e2e_playwright_verify.py (Headless E2E)"] --> GATE
    GATE -- "PASS (임계치 충족)" --> REL["Release 허용"]
    GATE -- "FAIL (퇴행 탐지)" --> BLK["배포 자동 차단"]
    GATE --> VIZ["04_visualize_demo.py -> ch17_ci_gate_waterfall.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch17_langfuse_observability_and_ci_regression/
├── README.md                          # 단원 안내서
├── 01_langfuse_dataset_experiment.py  # create_langfuse_client(): LangFuse 데이터셋 실험 연동
├── 02_ci_regression_gate.py           # evaluate_release_gate(): 4대 품질 임계치 자동 차단 게이트
├── 03_e2e_playwright_verify.py        # run_test_1~3: Playwright Headless UI & 스키마 E2E 검증
└── 04_visualize_demo.py               # main(): CI 게이트 PASS/FAIL 배지 & Span 워터폴 차트 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
# LangFuse(선택) 및 DB 기동 후 실행
python chapters/ch17_langfuse_observability_and_ci_regression/02_ci_regression_gate.py

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (CI 회귀 게이트 임계치 검증)**:
  > "`02_ci_regression_gate.py`의 `evaluate_release_gate()`를 실행해 통과 기준(Faithfulness ≥ 0.80, Trajectory ≥ 0.85 등)과 판정 결과를 보고해줘."

- **프롬프트 예시 2 (LangFuse 실험 & 트레이싱 점검)**:
  > "`01_langfuse_dataset_experiment.py`를 실행해 버전별 실험 기록 방식과 오프라인 폴백 동작을 설명해줘."

- **프롬프트 예시 3 (CI 게이트 워터폴 시각화 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch17_ci_gate_waterfall.html`을 생성해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch17_langfuse_observability_and_ci_regression/01_langfuse_dataset_experiment.py
python chapters/ch17_langfuse_observability_and_ci_regression/02_ci_regression_gate.py
python chapters/ch17_langfuse_observability_and_ci_regression/03_e2e_playwright_verify.py
python chapters/ch17_langfuse_observability_and_ci_regression/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch17_ci_gate_waterfall.html`](../../datas/viz/ch17_ci_gate_waterfall.html) · [`docs/viz/ch17_ci_gate_waterfall.html`](../../docs/viz/ch17_ci_gate_waterfall.html)
- **Web PPT 라이브 미리보기:** [ch17_ci_gate_waterfall.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch17_ci_gate_waterfall.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 4대 회귀 임계치(Faithfulness, Trajectory, Read-Only Guardrail, 고아 노드 비율)가 코드로 검증되는가?
- [ ] 프롬프트/모델 변경 시 CI 단계에서 품질 퇴행을 자동 차단할 수 있는가?
- [ ] `datas/viz/ch17_ci_gate_waterfall.html`의 워터폴 차트가 정상 생성되었는가?

> **💡 실무 팁 (Production Tip):** CI 게이트는 전체 Golden Set을 매일 밤(Nightly) 정밀 평가하고, PR 단계에서는 핵심 5~10건 스모크 게이트로 빠르게 회귀 여부를 차단하도록 2단 구성하는 것이 효율적입니다.
