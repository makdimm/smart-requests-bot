FROM python:3.11-alpine

WORKDIR /app

# Устанавливаем зависимости
RUN pip install --no-cache-dir fastapi uvicorn[standard] httpx pydantic

COPY . .

EXPOSE 8080

CMD ["python", "server.py"]
