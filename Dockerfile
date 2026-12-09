FROM python:3.11-slim-bookworm AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update \
    && apt-get install --no-install-recommends -y swi-prolog-nox \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /srv/app

FROM base AS app

COPY requirements.txt ./
RUN pip install -r requirements.txt 'gunicorn==27.0.1' && pip check

RUN groupadd --gid 1000 app \
    && useradd --uid 1000 --gid app --no-create-home app \
    && install -d -o app -g app /srv/app/data

COPY . .

ENV WSGI_APP="app:create_app()"
USER app
EXPOSE 5000
HEALTHCHECK --interval=5s --timeout=3s --start-period=15s --retries=5 \
    CMD ["python", "tests/python/test_salud.py"]

CMD ["sh", "-c", "exec gunicorn --workers 1 --threads 1 --bind \"0.0.0.0:${PORT:-5000}\" \"$WSGI_APP\""]
