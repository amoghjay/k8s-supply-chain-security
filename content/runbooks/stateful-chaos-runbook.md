---
title: "Stateful Chaos Resilience Runbook"
status: "active"
summary: "Operational playbook for validating persistence and pod placement safety."
icon: "book-check"
problem: "Stateful services required a repeatable verification process for disruption scenarios."
action: "Created a runbook sequence for persistence validation, anti-affinity checks, and controlled disruption drills."
outcome: "Improved incident readiness with a consistent operational response baseline."
tools:
  - Kubernetes
  - PVC
  - Anti-affinity
  - Chaos Testing
---
## Objective

Ensure stateful services remain stable during rescheduling and node churn.

## Steps

1. Confirm PVC binding and storage class health.
2. Validate anti-affinity policy on Redis and Minio.
3. Trigger controlled disruption in benchmarking environment.
4. Check data continuity and routing-table integrity.
5. Record incident signals and feed findings to policy baselines.
