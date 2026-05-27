# LogStorm — Distributed Real-Time Log Intelligence Platform

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Production-green?style=for-the-badge&logo=fastapi)
![Kafka](https://img.shields.io/badge/Kafka-Streaming-black?style=for-the-badge&logo=apachekafka)
![Elasticsearch](https://img.shields.io/badge/Elasticsearch-Search-yellow?style=for-the-badge&logo=elasticsearch)
![Redis](https://img.shields.io/badge/Redis-Realtime-red?style=for-the-badge&logo=redis)
![React](https://img.shields.io/badge/React-Dashboard-blue?style=for-the-badge&logo=react)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue?style=for-the-badge&logo=docker)

### AI-Powered Distributed Observability Platform

*A production-style real-time log intelligence and AI Ops platform inspired by Datadog, Splunk, ELK Stack, and Grafana Loki.*

</div>

---

#  Overview

LogStorm is a distributed real-time observability and AI Ops platform designed to collect, process, analyze, search, and stream logs at scale.

The platform ingests logs from:

- Docker containers
- Linux servers
- Kubernetes pods
- Backend microservices

and processes them in real time using:

- Kafka event streaming
- Elasticsearch indexing
- Redis Pub/Sub
- FastAPI microservices
- WebSocket streaming
- React dashboards

The system performs:

✅ Real-time log ingestion  
✅ Distributed event streaming  
✅ Centralized log indexing  
✅ Live log monitoring  
✅ Search & filtering  
✅ Real-time anomaly detection  
✅ Alert generation  
✅ AI Ops-style alert streaming  

---

# Key Features

##  Real-Time Log Streaming
- Kafka-based event-driven pipeline
- Live WebSocket streaming
- Distributed ingestion architecture

##  AI Ops Dashboard
- Live observability dashboard
- Active incident monitoring
- Real-time alert updates
- Distributed alert persistence

##  Distributed Alert Engine
- Detects abnormal error spikes
- Generates real-time incidents
- Redis Pub/Sub alert streaming
- Persistent alert history

## Search & Query System
- Elasticsearch-powered search
- Filter by:
  - service
  - level
  - message
- Fast distributed querying

## Microservices Architecture
- Independent FastAPI services
- Event-driven communication
- Horizontally scalable design

---

#  System Architecture

```text
                   ┌──────────────────┐
                   │  Client Services │
                   │ Docker/K8s/Linux │
                   └────────┬─────────┘
                            │
                            ▼
                 ┌────────────────────┐
                 │   API Gateway      │
                 │  FastAPI Ingestion │
                 └────────┬───────────┘
                          │
                          ▼
                 ┌────────────────────┐
                 │       Kafka        │
                 │  Event Streaming   │
                 └────────┬───────────┘
                          │
          ┌───────────────┴────────────────┐
          ▼                                ▼
 ┌──────────────────┐          ┌──────────────────┐
 │  Parser Service  │          │  Alert Engine    │
 │ Log Enrichment   │          │ Anomaly Detection│
 └────────┬─────────┘          └────────┬─────────┘
          │                              │
          ▼                              ▼
 ┌──────────────────┐          ┌──────────────────┐
 │ Elasticsearch    │          │ Redis Pub/Sub    │
 │ Distributed Logs │          │ Alert Streaming  │
 └────────┬─────────┘          └────────┬─────────┘
          │                              │
          └──────────────┬──────────────┘
                         ▼
              ┌────────────────────┐
              │  Search Service    │
              │ FastAPI + WS APIs  │
              └────────┬───────────┘
                       ▼
              ┌────────────────────┐
              │ React Dashboard    │
              │ AI Ops Interface   │
              └────────────────────┘