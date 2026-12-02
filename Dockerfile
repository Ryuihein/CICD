FROM python:3.11-slim
WORKDIR /app
COPY rq.txt .
RUN pip install --no-cache-dir --retries 5 --timeout 120 -r rq.txt
COPY . .
CMD ["python", "app.py"]
