FROM python:3.12-slim
WORKDIR /app
COPY src/ ./src/
ENV TASKFLOW_PORT=8099 TASKFLOW_DB_PATH=/data/taskflow.db
EXPOSE 8099
HEALTHCHECK --interval=30s --timeout=3s CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8099/healthz')"
CMD ["python3", "src/backend/server.py"]
