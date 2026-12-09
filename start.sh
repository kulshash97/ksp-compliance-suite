#!/usr/bin/env bash
set -e

streamlit run frontend/app.py \
    --server.port 8501 \
    --server.address 127.0.0.1 \
    --server.baseUrlPath /portal \
    --server.headless true \
    --server.enableCORS false \
    --server.enableXsrfProtection false \
    --server.enableWebsocketCompression false &

exec uvicorn backend.app.main:app --host 0.0.0.0 --port ${PORT:-8000}
