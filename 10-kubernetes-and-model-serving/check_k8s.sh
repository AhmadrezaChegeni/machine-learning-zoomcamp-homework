#!/usr/bin/env bash
set -euo pipefail

CLUSTER_NAME="mlzoomcamp-2026"
CONTEXT="kind-${CLUSTER_NAME}"

kubectl --context "$CONTEXT" apply -f deployment.yaml -f service.yaml
kubectl --context "$CONTEXT" rollout status deployment/zoomcamp-model --timeout=120s
kubectl --context "$CONTEXT" get pods,svc

kubectl --context "$CONTEXT" port-forward svc/zoomcamp-model 9696:9696 >/tmp/pf.log 2>&1 &
PF_PID=$!
trap 'kill $PF_PID 2>/dev/null || true' EXIT

sleep 2
python /workspaces/machine-learning-zoomcamp-homework/05-deploying-machine-learning-models/reference/q6_test.py
