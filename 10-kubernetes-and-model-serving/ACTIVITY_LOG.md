# Homework 10 Terminal & Cluster Activity Log

- **Cluster:** `mlzoomcamp-2026` (`kind-mlzoomcamp-2026`, Kubernetes `v1.37.0`)[cite: 1]
- **Loaded Image:** `zoomcamp-model:2026-hw10` (`docker.io/library/zoomcamp-model:2026-hw10`, `227MB`, verified via `crictl images` and logged in `q5_load_image.txt`)[cite: 4]
- **Manifests:** `deployment.yaml` and `service.yaml` applied to `mlzoomcamp-2026`
- **Verification:** `kubectl` rollout succeeded (`zoomcamp-model` Pod `Running`, Service `ClusterIP` on port `9696`), and `q6_test.py` returned `{'conversion_probability': 0.769799, 'conversion': True}`
