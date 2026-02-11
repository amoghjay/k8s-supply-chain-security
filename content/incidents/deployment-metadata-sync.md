---
title: "Deployment Metadata Sync Gap"
severity: "medium"
date: "2025-12-14"
symptom: "Testnet/mainnet promotions missed commit metadata updates."
summary: "Restored end-to-end deployment traceability across all environments."
icon: "git-compare"
problem: "Upper-environment promotions lacked metadata updates, breaking compare links and deployment context."
action: "Added missing YAML parse/update stages and standardized previous-commit tracking."
outcome: "Recovered consistent deployment traceability across benchmarking, staging, testnet, and mainnet."
tools:
  - GitHub Deployments
  - YAML
  - Kargo
  - ArgoCD
---
Found a promotion path bug where metadata update steps were incomplete for upper environments.

Fixes and outcomes:

- Added missing YAML parse/update steps for testnet and mainnet.
- Standardized `previousCommit` handling across environments.
- Recovered compare URLs and deployment labeling consistency.
