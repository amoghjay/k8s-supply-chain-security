---
title: "GitOps Promotion Flow"
status: "healthy"
summary: "Unified promotion model from benchmarking to mainnet with deployment traceability."
icon: "workflow"
problem: "Promotion paths were fragmented across environments, making release provenance hard to follow."
action: "Unified image promotion and metadata updates into a single GitOps-aligned promotion model."
outcome: "Clear commit-to-environment traceability with repeatable release verification signals."
tools:
  - GitHub Actions
  - Kargo
  - ArgoCD
  - Kubernetes
---
Promotion path:

1. Build and push image.
2. Update environment config with deployment metadata.
3. Promote sequentially across benchmarking, staging, testnet, and mainnet.
4. Verify via ArgoCD sync status and notification signals.
