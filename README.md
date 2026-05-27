# LogStorm — Distributed Real-Time AI Ops Platform

<p align="center">

<img src="https://img.shields.io/badge/FastAPI-Backend-green?style=for-the-badge&logo=fastapi" />
<img src="https://img.shields.io/badge/Kafka-Streaming-black?style=for-the-badge&logo=apachekafka" />
<img src="https://img.shields.io/badge/Elasticsearch-Search-blue?style=for-the-badge&logo=elasticsearch" />
<img src="https://img.shields.io/badge/Redis-Realtime-red?style=for-the-badge&logo=redis" />
<img src="https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react" />
<img src="https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker" />

</p>

---

#  Overview

LogStorm is a **distributed real-time AI Ops and observability platform** built using modern cloud-native technologies.

The platform collects logs from distributed systems, processes them in real time, detects anomalies, generates alerts, and visualizes incidents through a live AI Ops dashboard.

LogStorm demonstrates:

- Distributed Systems Engineering
- Event-Driven Architecture
- Real-Time Streaming Pipelines
- Cloud-Native Backend Engineering
- Observability & Monitoring
- AI Ops Foundations
- Async Microservices Communication

---

#  Features

## ✅ Real-Time Log Ingestion

- FastAPI ingestion APIs
- Kafka streaming pipeline
- Distributed log processing

---

## ✅ Search & Observability

- Elasticsearch indexing
- Real-time log querying
- Full-text search APIs
- Live streaming dashboards

---

## ✅ AI Ops Alert Engine

- Real-time anomaly detection
- Error spike monitoring
- Threshold-based alerting
- Distributed alert streaming

---

## ✅ Real-Time Dashboard

- React + Tailwind frontend
- Live logs
- Active incident alerts
- AI Ops dashboard UI

---

## ✅ Distributed Architecture

- Kafka event streaming
- Redis Pub/Sub
- Microservices communication
- Async websocket streaming

---

#  System Architecture

```text
                        ┌────────────────────┐
                        │  Docker Containers │
                        │  Kubernetes Pods   │
                        │  Linux Servers     │
                        └─────────┬──────────┘
                                  │
                                  ▼
                     ┌────────────────────────┐
                     │ FastAPI API Gateway    │
                     │ Log Ingestion Service  │
                     └─────────┬──────────────┘
                               │
                               ▼
                    ┌─────────────────────────┐
                    │ Kafka Event Streaming   │
                    │ Topic: raw-logs         │
                    └─────────┬───────────────┘
                              │
             ┌────────────────┴────────────────┐
             ▼                                 ▼

 ┌──────────────────────┐          ┌─────────────────────┐
 │ Parser Service       │          │ Alert Engine        │
 │ Elasticsearch Index  │          │ Anomaly Detection   │
 └──────────┬───────────┘          └──────────┬──────────┘
            │                                  │
            ▼                                  ▼

 ┌──────────────────────┐          ┌─────────────────────┐
 │ Elasticsearch        │          │ Redis Pub/Sub       │
 │ Real-Time Search     │          │ Alert Persistence   │
 └──────────┬───────────┘          └──────────┬──────────┘
            │                                  │
            └────────────────┬─────────────────┘
                             ▼

                  ┌──────────────────────┐
                  │ Search Service       │
                  │ WebSocket Streaming  │
                  └──────────┬───────────┘
                             │
                             ▼

                  ┌──────────────────────┐
                  │ React Dashboard      │
                  │ AI Ops UI            │
                  └──────────────────────┘
```

---

#  Tech Stack

## Backend

- FastAPI
- Python
- Kafka
- Redis
- Elasticsearch

## Frontend

- React
- Tailwind CSS
- WebSockets

## Infrastructure

- Docker
- Docker Compose

## Future Cloud-Native Stack

- Kubernetes
- Helm
- Prometheus
- Grafana
- OpenTelemetry

---

# 📂 Project Structure

```text
logstorm/
│
├── backend/
│   │
│   ├── api-gateway/
│   │   └── main.py
│   │
│   ├── parser-service/
│   │   └── consumer.py
│   │
│   ├── search-service/
│   │   └── main.py
│   │
│   ├── alert-service/
│   │   └── alert_engine.py
│   │
│   ├── ai-service/
│   │
│   ├── anomaly-service/
│   │
│   └── shared/
│
├── frontend/
│   └── dashboard/
│       ├── src/
│       └── package.json
│
├── infra/
│   └── docker/
│       └── docker-compose.yml
│
└── README.md
```

---

#  Services

| Service | Description |
|---|---|
| API Gateway | Receives logs |
| Parser Service | Processes Kafka logs |
| Elasticsearch | Stores searchable logs |
| Search Service | Search APIs + WebSockets |
| Alert Engine | Detects anomalies |
| Redis | Alert streaming + persistence |
| React Dashboard | Real-time UI |

---

#  Real-Time Pipeline

```text
FastAPI
   ↓
Kafka
   ↓
Parser Service
   ↓
Elasticsearch
   ↓
Search APIs/WebSockets
   ↓
React Dashboard
```

---

#  Alert Pipeline

```text
Kafka
   ↓
Alert Engine
   ↓
Redis Pub/Sub
   ↓
Redis Persistence
   ↓
Search Service
   ↓
Dashboard Alerts
```

---

#  Installation & Setup

---

# 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/logstorm.git

cd logstorm
```

---

# 2️⃣ Start Infrastructure

Go to:

```bash
cd infra/docker
```

Run:

```bash
docker compose up -d
```

This starts:

- Kafka
- Zookeeper
- Redis
- Elasticsearch
- Kibana

---

# 3️⃣ Start API Gateway

```bash
cd backend/api-gateway

python -m venv venv

.\venv\Scripts\activate

pip install fastapi uvicorn kafka-python

uvicorn main:app --reload
```

Runs on:

```text
http://127.0.0.1:8000
```

Swagger Docs:

```text
http://127.0.0.1:8000/docs
```

---

# 4️⃣ Start Parser Service

```bash
cd backend/parser-service

python -m venv venv

.\venv\Scripts\activate

pip install kafka-python elasticsearch==8.12.0

python consumer.py
```

---

# 5️⃣ Start Search Service

```bash
cd backend/search-service

python -m venv venv

.\venv\Scripts\activate

pip install fastapi uvicorn elasticsearch==8.12.0 redis

uvicorn main:app --reload --port 8001
```

Runs on:

```text
http://127.0.0.1:8001
```

---

# 6️⃣ Start Alert Engine

```bash
cd backend/alert-service

python -m venv venv

.\venv\Scripts\activate

pip install kafka-python redis

python alert_engine.py
```

---

# 7️⃣ Start Frontend

```bash
cd frontend/dashboard

npm install

npm run dev
```

Runs on:

```text
http://localhost:5174
```

---

#  Testing Log Ingestion

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

POST:

```json
{
  "service": "payment-service",
  "level": "ERROR",
  "message": "database timeout"
}
```

---

#  Elasticsearch Verification

Open:

```text
http://localhost:9200/logs/_search?pretty
```

---

#  Trigger Alerts

POST the same ERROR log 5–6 times quickly.

The dashboard will show:

- Active Alerts
- Live Incident Streaming

---

#  Dashboard Features

## Live Logs

- Real-time log streaming
- Error monitoring
- Service observability

## Active Alerts

- Distributed alert engine
- Error spike detection
- Incident visibility

---

#  AI Ops Roadmap

Upcoming AI capabilities:

- AI Incident Summaries
- Root Cause Analysis
- Semantic Log Search
- Embeddings + Vector Search
- RAG Pipeline
- Failure Explanations
- Remediation Suggestions
- AI Incident Timelines

---

#  Future Production Features

- JWT Authentication
- RBAC
- Kubernetes Deployment
- Helm Charts
- Prometheus Metrics
- Grafana Dashboards
- OpenTelemetry Tracing
- Multi-Tenant Architecture
- Intelligent Alert Suppression
- Adaptive Anomaly Detection

---

#  Engineering Concepts Demonstrated

- Distributed Systems
- Event-Driven Architecture
- Streaming Pipelines
- Real-Time Systems
- Async Communication
- WebSockets
- Observability Engineering
- Cloud-Native Design
- AI Ops Foundations
- Fault-Tolerant Architecture

---

#  Resume Value

LogStorm demonstrates:

✅ Backend Engineering  
✅ Distributed Systems  
✅ Kafka Streaming  
✅ Real-Time Processing  
✅ Elasticsearch  
✅ Redis Pub/Sub  
✅ Microservices  
✅ Cloud-Native Thinking  
✅ Observability Engineering  
✅ AI Systems Foundations

---

#  Future Improvements

- Kubernetes deployment
- Horizontal autoscaling
- AI-powered RCA
- LLM integration
- OpenTelemetry tracing
- Prometheus metrics
- Grafana dashboards
- Distributed tracing correlation
- Predictive anomaly detection

---

#  Author

**Sharmishta**

Computer Science Engineering Student  
Backend Engineering • Distributed Systems • AI Ops • Cloud-Native Systems

---

#  Final Notes

LogStorm is designed as a production-style distributed observability platform inspired by:

- Datadog
- Splunk
- Grafana Loki
- ELK Stack
- AI Ops platforms

This project focuses heavily on:

- scalability
- observability
- real-time streaming
- distributed architecture
- backend engineering
- cloud-native systems
- AI-driven operations

---