---
title: "INC-8 Stateful Service Restarts"
severity: "high"
date: "2025-12-17"
symptom: "Node rotation triggered co-located restarts and state loss risk."
summary: "Added persistence and placement controls to protect Redis/Minio/shardmgr continuity."
icon: "siren"
problem: "Co-located stateful services restarted together during node churn, impacting routing stability."
action: "Introduced PVC-backed persistence and anti-affinity controls for Redis, Minio, and shard managers."
outcome: "Reduced cascading restart risk and established a safer baseline for chaos and node-rotation events."
tools:
  - Kubernetes
  - Redis
  - Minio
  - Stateful Workloads
---
During chaos testing, co-located stateful pods restarted together, impacting routing stability.

Mitigations implemented:

- Added PVCs for Redis, Minio, and shard managers.
- Introduced anti-affinity to prevent critical co-location.
- Established a safer baseline for node churn scenarios.
