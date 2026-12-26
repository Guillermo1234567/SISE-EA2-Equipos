FROM python:3.12-slim
WORKDIR /app
COPY frontend/ ./
EXPOSE 8080
CMD ["python", "server.py"]