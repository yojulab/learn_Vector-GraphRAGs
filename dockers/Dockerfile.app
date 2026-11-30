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

ARG REPO_URL=https://github.com/yojulab/learn_Vector-GraphRAGs.git
ARG GIT_BRANCH=develop

WORKDIR /apps
RUN git clone -b "${GIT_BRANCH}" "${REPO_URL}" /apps/learn_Vector-GraphRAGs

WORKDIR /apps/learn_Vector-GraphRAGs
RUN cp -n .env.local.example .env.local || true
RUN uv pip install --system --no-cache -r pyproject.toml

ENV PYTHONPATH=/apps/learn_Vector-GraphRAGs

CMD ["tail", "-f", "/dev/null"]
