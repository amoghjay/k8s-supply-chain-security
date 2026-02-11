---
title: "Kubernetes NetworkPolicy Hardening"
status: "improving"
summary: "Designed default-deny component-scoped policies for radius-core services."
icon: "shield-check"
problem: "Core workloads lacked strict east-west traffic controls, increasing lateral movement and misconfiguration risk."
action: "Designed feature-gated default-deny NetworkPolicies with explicit ingress/egress and DNS allowlists."
outcome: "Improved security posture with component-scoped traffic paths validated in benchmarking before wider rollout."
tools:
  - Kubernetes
  - NetworkPolicy
  - Helm
  - ArgoCD
---
Built feature-gated NetworkPolicies with explicit ingress and egress rules.

- Added DNS allowlists for kube-dns and node-local DNS.
- Scoped service-to-service communication by component role.
- Validated in benchmarking first before promotion to upper environments.
