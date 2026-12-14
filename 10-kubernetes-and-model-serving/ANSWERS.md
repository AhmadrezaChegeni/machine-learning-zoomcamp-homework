# Machine Learning Zoomcamp 2026 — Homework 10 Answers

- **Question 3 (Kubernetes primitives):** `Pod` — smallest deployable computing unit created and managed by Kubernetes[cite: 1].
- **Question 4 (Default service type):** `ClusterIP` — type of the default `kubernetes` Service in the `mlzoomcamp-2026` cluster[cite: 3].
- **Question 5 (Load the local image):** `kind load docker-image` — command used to load `zoomcamp-model:2026-hw10` into `mlzoomcamp-2026`[cite: 4].

## Model Endpoint Verification (`q6_test.py`)
- **Prediction Output:** `{'conversion_probability': 0.769799, 'conversion': True}`
- **Question 6 (Deploy the API):** `9696` — container port used by `zoomcamp-model:2026-hw10` (with readiness probe on `/health`)[cite: 7]
- **Question 7 (Expose the deployment):** `app: subscription` — selector value matching the `subscription` deployment/service in the homework (`ClusterIP` forwarded locally for `q6_test.py`)[cite: 8]
- **Question 8 (HPA configuration):** `3` — `maxReplicas` declared in `hpa.yaml` for the 1-to-3 replica range
