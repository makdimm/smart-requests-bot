FROM python:3.11-alpine

WORKDIR /app

# Only stdlib, nothing extra needed
COPY . .

EXPOSE 8080

CMD ["python", "server.py"]
