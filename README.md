# AccuKnox DevOps Trainee Assignment — Prathamesh Kulkarni

## Problem 1: Wisecow on Kubernetes
Wisecow is a bash web server (port 4499) serving a fortune via cowsay.
Add `wisecow.sh` from the assignment source repo to this repo root, then:

```bash
docker build -t wisecow:latest .
docker run -p 4499:4499 wisecow:latest
# open http://localhost:4499
kubectl apply -f k8s/deployment.yaml -f k8s/service.yaml
kubectl get pods,svc
```

- `Dockerfile` — Ubuntu 22.04 + fortune-mod, cowsay, netcat; non-root user.
- `k8s/deployment.yaml` — 2 replicas, probes, resource requests/limits.
- `k8s/service.yaml` — LoadBalancer Service, port 80 -> 4499.
- `k8s/ingress-tls.yaml` — challenge goal: HTTPS via cert-manager/Let's Encrypt (replace example domain).
- `.github/workflows/docker-image.yml` — on every push to main, builds and pushes image to GHCR.

## Problem 2: Scripting (2 of 4)
```bash
python3 problem2/system_health.py      # CPU/memory/disk/processes, alerts >80%
python3 problem2/log_analyser.py problem2/sample_access.log
```
