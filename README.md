# Kubernetes Supply Chain Security with Kyverno and Cosign

A production-ready implementation of container image trust enforcement in Kubernetes using Kyverno policy engine and Cosign keyless signing.

## Overview

This project demonstrates a complete zero-trust supply chain security solution that:
- **Verifies image signatures** - Only deploys images signed by your CI/CD pipeline
- **Enforces SBOM attestations** - Requires cryptographically signed Software Bill of Materials
- **Prevents mutable tags** - Blocks `:latest` and other mutable tags
- **Provides visibility** - Policy Reporter UI for monitoring enforcement
- **Zero secrets** - Uses GitHub OIDC for keyless signing (no private keys to manage)

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│ GitHub Actions (CI/CD)                                      │
│  1. Build Docker image                                      │
│  2. Sign with Cosign (keyless/OIDC)                        │
│  3. Generate SBOM with Syft                                │
│  4. Attest SBOM to image                                   │
│  5. Push to Docker Hub                                     │
└────────────────┬────────────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────────────────┐
│ Kubernetes Cluster                                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Kyverno Admission Controller                         │  │
│  │  • Verify image signature (keyless)                  │  │
│  │  • Verify SBOM attestation exists                    │  │
│  │  • Check certificate identity matches GitHub         │  │
│  │  • Validate signature in Rekor transparency log      │  │
│  └──────────────────────────────────────────────────────┘  │
│                        │                                    │
│                ┌───────┴────────┐                          │
│                ▼                ▼                           │
│            ✅ Allow          ❌ Block                       │
│         (signed image)   (unsigned/invalid)                │
└─────────────────────────────────────────────────────────────┘
```

## Components

| Component | Version | Purpose |
|-----------|---------|---------|
| **Kyverno** | Latest | Policy engine for admission control |
| **Cosign** | v2.x | Image signing and verification |
| **Syft** | Latest | SBOM generation (CycloneDX format) |
| **Policy Reporter** | Latest | Web UI for policy monitoring |
| **Rekor** | Public | Sigstore transparency log |

## Quick Start

### Prerequisites

- Kubernetes cluster (Docker Desktop, minikube, kind, or cloud)
- kubectl CLI installed
- Helm 3.x installed
- Docker Hub account
- GitHub repository with Actions enabled

### 1. Install Kyverno

```bash
helm repo add kyverno https://kyverno.github.io/kyverno/
helm repo update
helm install kyverno kyverno/kyverno -n kyverno --create-namespace
```

### 2. Install Policy Reporter (Optional)

```bash
helm repo add policy-reporter https://kyverno.github.io/policy-reporter
helm upgrade --install policy-reporter policy-reporter/policy-reporter \
  --create-namespace -n policy-reporter \
  --set ui.enabled=true \
  --set plugin.kyverno.enabled=true \
  --set plugin.kyverno.blockReports.enabled=true \
  --set plugin.kyverno.blockReports.eventNamespace=default \
  --set ui.plugins.kyverno=true
```

### 3. Configure GitHub Secrets

Add these secrets to your GitHub repository:
- `DOCKERHUB_USERNAME` - Your Docker Hub username
- `DOCKERHUB_TOKEN` - Docker Hub access token

### 4. Deploy Kyverno Policies

```bash
# Apply all policies
kubectl apply -f policies/

# Verify policies are active
kubectl get clusterpolicies
```

### 5. Build and Sign an Image

```bash
# Trigger the workflow by creating a tag
git tag v1.0.0
git push origin v1.0.0

# GitHub Actions will:
# - Build the image
# - Sign it with Cosign (keyless)
# - Generate SBOM with Syft
# - Attest SBOM to the image
# - Push to Docker Hub
```

## Security Policies

### 1. Image Signature Verification (`require-signed-images.yaml`)

**Enforces:**
- Images must be signed by GitHub Actions workflow
- Certificate issuer must be `https://token.actions.githubusercontent.com`
- Certificate subject must match `^https://github.com/amoghjay/`
- Signature must exist in Rekor transparency log

**Scope:** `portfolio-app` namespace

### 2. SBOM Attestation (`require-sbom-attestation.yaml`)

**Enforces:**
- Images must have a signed CycloneDX SBOM attestation
- SBOM must be signed by the same GitHub Actions workflow
- Predicate type: `https://cyclonedx.org/bom`

**Scope:** `portfolio-app` namespace

### 3. Disallow Latest Tag (`disallow-latest-tag.yaml`)

**Enforces:**
- Images must have explicit version tags
- Blocks `:latest` and untagged images
- Ensures immutable deployments

**Scope:** `portfolio-app` namespace

## Usage Examples

### Deploy a Signed Image (Allowed)

```bash
kubectl apply -f manifests/signed-pod.yaml
```

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: signed
  namespace: portfolio-app
spec:
  containers:
  - image: amoghjay1908/k8s-supply-chain-demo:v1.0.1
    name: signed
```

**Result:** Pod is created successfully

### Try to Deploy Unsigned Image (Blocked)

```bash
kubectl run unsigned -n portfolio-app --image=nginx:latest
```

**Result:**
```
Error: admission webhook denied the request:
policy require-signed-images/check-image-signature failed:
no signatures found
```

## Testing

### Verify Image Signature

```bash
cosign verify \
  --certificate-identity-regexp="https://github.com/amoghjay/" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com" \
  amoghjay1908/k8s-supply-chain-demo:v1.0.1
```

### Verify SBOM Attestation

```bash
cosign verify-attestation \
  --type cyclonedx \
  --certificate-identity-regexp="https://github.com/amoghjay/" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com" \
  amoghjay1908/k8s-supply-chain-demo:v1.0.1
```

### Check Policy Reports

```bash
# View all policy reports
kubectl get policyreports -A

# View specific report details
kubectl describe policyreport <report-name> -n portfolio-app
```

### Access Policy Reporter UI

```bash
# Port-forward to access UI
kubectl port-forward -n policy-reporter svc/policy-reporter-ui 8080:8080

# Open in browser: http://localhost:8080
```

## Configuration

### Update GitHub Username

If your GitHub username is different, update these files:

1. **policies/require-signed-images.yaml**
```yaml
subjectRegExp: "^https://github.com/YOUR_USERNAME/"
```

2. **policies/require-sbom-attestation.yaml**
```yaml
subjectRegExp: "^https://github.com/YOUR_USERNAME/"
```

### Update Docker Hub Username

Update the workflow file:

**.github/workflows/build-sign-attest.yaml**
```yaml
images: YOUR_DOCKERHUB_USERNAME/k8s-supply-chain-demo
```

And the SBOM policy:

**policies/require-sbom-attestation.yaml**
```yaml
imageReferences:
  - "docker.io/YOUR_DOCKERHUB_USERNAME/*"
```

## Troubleshooting

### Issue: "No signatures found"

**Cause:** Image was not signed by GitHub Actions

**Solution:** 
- Verify GitHub Actions workflow completed successfully
- Check that the image tag matches what was built
- Ensure GitHub secrets are configured correctly

### Issue: "SBOM attestation not found"

**Cause:** SBOM predicate type mismatch or attestation wasn't created

**Solution:**
- Verify workflow includes SBOM generation step
- Check predicate type is `https://cyclonedx.org/bom` (not `/schema`)
- Verify Syft generated the SBOM: `cosign verify-attestation --type cyclonedx <image>`

### Issue: "Image pull failed - no matching manifest for arm64"

**Cause:** Image not built for Apple Silicon architecture

**Solution:**
- Ensure workflow includes: `platforms: linux/amd64,linux/arm64`
- Rebuild and push a new tag

### Issue: Policy Reporter UI is empty

**Cause:** Block reports not enabled

**Solution:**
```bash
helm upgrade policy-reporter policy-reporter/policy-reporter \
  -n policy-reporter \
  --set plugin.kyverno.blockReports.enabled=true \
  --reuse-values
```

## Monitoring

### View Policy Violations

```bash
# Check Kubernetes events for policy violations
kubectl get events -n default \
  --field-selector reason=PolicyViolation \
  --sort-by='.lastTimestamp'
```

### Check Kyverno Logs

```bash
kubectl logs -n kyverno -l app.kubernetes.io/component=admission-controller
```

### Policy Reporter Metrics

Access metrics at: `http://localhost:8080/metrics` (when port-forwarded)

## Learning Resources

- [Kyverno Documentation](https://kyverno.io/)
- [Cosign Documentation](https://docs.sigstore.dev/cosign/overview/)
- [Sigstore Project](https://www.sigstore.dev/)
- [CycloneDX SBOM Format](https://cyclonedx.org/)
- [SLSA Framework](https://slsa.dev/)

## License

MIT

## Acknowledgments
- Sigstore community for keyless signing innovation
- Kyverno team for the powerful policy engine

---

**Built with ❤️ for secure Kubernetes deployments**
