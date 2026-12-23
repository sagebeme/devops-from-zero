# The shop in a box. Runs as duka, on port 8000.
FROM python:3.14-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --system --no-create-home --uid 10001 duka && install -d -o duka -g duka /data

COPY duka.py .

ARG VERSION=dev
ENV APP_VERSION=$VERSION DUKA_DATA=/data/duka.db
USER 10001
EXPOSE 8000
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/readyz')"]
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--threads", "4", "--no-control-socket", "--worker-tmp-dir", "/dev/shm", "duka:app"]
