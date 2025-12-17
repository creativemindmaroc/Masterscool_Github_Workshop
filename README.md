# 🚀 Advanced Backend Workshop Project

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=for-the-badge&logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?style=for-the-badge&logo=docker)
![Architecture](https://img.shields.io/badge/Architecture-Clean-orange?style=for-the-badge)

## 📋 Project Overview

This repository demonstrates a **production-grade backend architecture** implemented in Python. It is designed to showcase best practices in modern web development, including:

- **Asynchronous I/O** handling with `async/await`.
- **Type Safety** using Pydantic V2 schemas.
- **Containerization** via multi-stage Docker builds.
- **Modular Design** following separation of concerns (Core, Schemas, API).

## 🛠 Technology Stack

- **Framework**: FastAPI (High performance, easy to learn, fast to code, ready for production)
- **Runtime**: Python 3.12+
- **Container**: Docker & Docker Compose
- **Testing**: Pytest integration

## 🏗 Architecture

The project follows a modular structure to ensure scalability and maintainability:

```
/app
  ├── /api          # Route handlers and endpoints
  ├── /core         # Global configurations and settings
  ├── /schemas      # Pydantic data models (Data Transfer Objects)
  └── main.py       # Application entry point
```

## 🚀 Getting Started

### Prerequisites

- Docker Desktop installed
- Git

### Running with Docker (Recommended)

To spin up the entire stack with a single command:

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`.

### API Documentation

Interactive API documentation (Swagger UI) is automatically generated and accessible at:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🧪 Future Roadmap

- Integration with Redis for caching.
- Implementation of JWT Authentication.
- Kubernetes deployment manifests (Helm charts).
