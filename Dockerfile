FROM node:22-slim AS frontend

WORKDIR /app

COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ .
RUN npm run build

FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY main.py .

COPY --from=frontend /app/dist frontend/dist

# Inside the container the server must listen on all interfaces.
ENV HOST=0.0.0.0
EXPOSE 5002

CMD ["python", "main.py"]
