FROM python:3.12-slim

ENV LANG=ko_KR.UTF-8 \
    LANGUAGE=ko_KR:ko \
    LC_ALL=ko_KR.UTF-8 \
    TZ=Asia/Seoul \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    wget \
    git \
    gcc \
    g++ \
    libpq-dev \
    postgresql-client \
    locales \
    && ln -snf /usr/share/zoneinfo/$TZ /etc/localtime \
    && echo $TZ > /etc/timezone \
    && sed -i '/ko_KR.UTF-8/s/^# //g' /etc/locale.gen \
    && locale-gen \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --upgrade pip uv

WORKDIR /app
COPY pyproject.toml /app/pyproject.toml
RUN uv pip install --system --no-cache -r pyproject.toml || pip install --no-cache-dir -e .

CMD ["uvicorn", "chapters.ch18_fastapi_mcp_serving_and_feedback_loop.01_fastapi_agent_server:app", "--host", "0.0.0.0", "--port", "8000"]
