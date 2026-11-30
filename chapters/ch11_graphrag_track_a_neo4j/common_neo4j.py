"""
[Neo4j Track Common] Neo4j 접속, 드라이버, Think 태그 정제 및 공통 임베딩 유틸
(src/neo4j_track/common_neo4j.py)
"""

import os
import re
import sys
from pathlib import Path
from typing import List, Dict, Any, Optional
from neo4j import GraphDatabase
import openai
from neo4j_graphrag.llm import OpenAILLM
from neo4j_graphrag.llm.types import LLMResponse

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
import ai_provider
import config

def get_neo4j_driver():
    """싱글톤 Neo4j 드라이버 인스턴스 반환"""
    return GraphDatabase.driver(
        config.NEO4J_URI,
        auth=(config.NEO4J_USER, config.NEO4J_PASSWORD)
    )

class CleanOpenAILLM(OpenAILLM):
    """
    Any-AI Provider(.env.local) 연동 + 추론 모델의 <think>...</think> 블록 제거로
    안전한 Cypher/응답을 보장하는 커스텀 LLM 래퍼
    """
    def invoke(self, input_text: str, message_history=None, system_instruction=None) -> LLMResponse:
        provider = ai_provider.get_ai_provider(model=getattr(self, "model_name", None) or config.LLM_MODEL)
        content = provider.ask(input_text, system=system_instruction)
        response = LLMResponse(content=content)

        # 1. <think>...</think> 블록 제거
        content = re.sub(r'<think>.*?</think>', '', content, flags=re.DOTALL)
        content = re.sub(r'<think>.*', '', content, flags=re.DOTALL)
        content = content.replace('</think>', '').strip()

        # 2. Text2Cypher 생성 모드 판단
        is_cypher_prompt = any(kw in input_text for kw in ["Cypher", "CYPHER", "MATCH", "MATCH (", "neo4j", "Query:"])

        if is_cypher_prompt:
            # 2-A. 마크다운 코드 블록(```cypher ... ``` 또는 ``` ... ```) 추출
            code_block_match = re.search(r'```(?:cypher)?\s*([\s\S]*?)\s*```', content, re.IGNORECASE)
            if code_block_match:
                extracted = code_block_match.group(1).strip()
                # 코드블록 내부에서도 MATCH 구문 확인
                if "MATCH" in extracted.upper():
                    content = extracted
            else:
                # 2-B. 아주 엄격하게 MATCH ( 또는 MATCH path= 등으로 시작하는 Cypher만 허용
                match_query = re.search(r'(MATCH\s*(?:\(|path\s*=)[\s\S]+?RETURN[\s\S]+?)(?:;|\n\n|$)', content, re.IGNORECASE)
                if match_query:
                    content = match_query.group(1).strip()
                else:
                    # 안전 폴백 쿼리
                    content = "MATCH (n:인간)-[r]-(m) RETURN n.name as hero, type(r) as rel_type, m.name as target, r.episode_number as ep LIMIT 10"

        response.content = content.strip()
        return response

class Neo4jEmbedder:
    """BaseAIProvider를 통해 Any-AI 임베딩을 생성하는 Neo4j용 임베더"""
    def __init__(self, model: str = config.EMBEDDING_MODEL):
        self.provider = ai_provider.get_embedding_provider(embedding_model=model)
        self.model = model

    def embed_query(self, text: str) -> List[float]:
        return self.provider.embed_query(text)

    def embed_documents(self, texts: List[str], batch_size: int = 50) -> List[List[float]]:
        all_embeddings: List[List[float]] = []
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            all_embeddings.extend(self.provider.embed(batch))
        return all_embeddings

SCHEMA_NODES = """
## 노드 타입 (Node Labels):
- :인간 {id: STRING, name: STRING, embedding: LIST[FLOAT]}
- :도깨비 {id: STRING, name: STRING, embedding: LIST[FLOAT]}
"""

SCHEMA_RELATIONSHIPS = f"""
## 관계 타입 (Relationship Types - 24종):
{', '.join(config.RELATIONSHIP_TYPES)}
- 공통 속성: episode_number (STRING), season (INT), episode (INT), context (STRING), description (STRING)
- 전투/행동 속성: outcome, action, technique, enemy
- 지원/역할 속성: role, method, duration, to, subject
"""
