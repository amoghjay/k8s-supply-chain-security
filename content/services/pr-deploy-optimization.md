---
title: "PR Deployment Optimization"
status: "healthy"
summary: "Reduced config-only PR deployment cycle from ~17-27 minutes to ~2 minutes."
icon: "gauge"
problem: "PR environments were taking too long to update, slowing review velocity and feedback loops."
action: "Split config-only vs code-change paths in CI and used registry-level retagging instead of full rebuilds."
outcome: "Deployment lead time dropped to ~2 minutes for config-only changes while preserving isolation and correctness."
tools:
  - GitHub Actions
  - Container Registry
  - Kubernetes
  - GitOps
---
Implemented differentiated CI paths for config-only and code changes and used registry-level image retagging for fast promotion.

- Preserved deployment correctness with PR-scoped tagging.
- Improved developer iteration speed and reduced queue pressure.
- Kept trunk behavior stable by adjusting workflow conditional logic.
