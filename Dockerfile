FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt "gunicorn>=23,<24" && useradd --create-home app && install -d -o app -g app /data
COPY container_lab.py container_backend.py ./
COPY deploy_templates ./deploy_templates
USER app
EXPOSE 8080
CMD ["gunicorn", "--bind=0.0.0.0:8080", "--workers=2", "container_lab:app"]
