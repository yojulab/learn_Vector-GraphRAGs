# 출판 전환용 5단 집필 가이드 (`BOOK_STYLE_GUIDE.md`)

모든 챕터의 `README.md`는 강의 교안이자 출판 원고 초안으로 사용할 수 있도록 아래 **5단 표준 구조**를 따릅니다.

1. **1. 문제 제기 (Why):** 기존 방식의 한계와 이 챕터가 해결하는 실무 문제
2. **2. 핵심 원리 (Concept):** 수학적·아키텍처적 원리 및 Mermaid 다이어그램
3. **3. 실습 구현 (Hands-on):** 단계별 실행 명령, 핵심 코드 스니펫, 기대 출력
4. **4. 검증 결과 (Benchmark / Verify):** `03_verify_check.py` 실행 결과 및 정량/정성 지표
5. **5. 실무 팁 (Production Tip):** 프로덕션 적용 시 주의사항, 비용·지연시간 트레이드오프

## 용어 표기 표준
- **VectorRAG**: 벡터 유사도 기반 검색 증강 생성
- **LPG (Labeled Property Graph)**: 노드 레이블·속성·방향성 엣지로 구성된 그래프 모델
- **EDD (Evaluation-Driven Development)**: 평가 지표와 Golden Dataset이 설계·배포를 주도하는 개발 방식
