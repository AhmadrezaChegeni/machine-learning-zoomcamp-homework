import json
from io import BytesIO
from pathlib import Path
from urllib import request

import numpy as np
import onnxruntime as ort
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "hair_classifier_v1.onnx"

MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32).reshape(3, 1, 1)
STD = np.array([0.229, 0.224, 0.225], dtype=np.float32).reshape(3, 1, 1)

session = ort.InferenceSession(
    str(MODEL_PATH),
    providers=["CPUExecutionProvider"],
)
INPUT_NAME = session.get_inputs()[0].name
OUTPUT_NAME = session.get_outputs()[0].name


def download_image(url: str) -> Image.Image:
    with request.urlopen(url) as resp:
        data = resp.read()
    return Image.open(BytesIO(data))


def prepare_image(img: Image.Image, target_size: tuple[int, int] = (200, 200)) -> np.ndarray:
    if img.mode != "RGB":
        img = img.convert("RGB")
    img = img.resize(target_size, Image.Resampling.BILINEAR)
    arr = np.asarray(img, dtype=np.float32) / 255.0
    chw = np.transpose(arr, (2, 0, 1))
    chw = (chw - MEAN) / STD
    return np.expand_dims(chw, axis=0).astype(np.float32)


def predict(url: str) -> float:
    img = download_image(url)
    x = prepare_image(img, target_size=(200, 200))
    raw_val = float(np.squeeze(session.run([OUTPUT_NAME], {INPUT_NAME: x})[0]))
    if 0.0 <= raw_val <= 1.0:
        return raw_val
    return float(1.0 / (1.0 + np.exp(-raw_val)))


def lambda_handler(event, context):
    if isinstance(event, str):
        event = json.loads(event)
    if isinstance(event, dict) and isinstance(event.get("body"), str):
        event = json.loads(event["body"])

    url = event.get("url") or event.get("image_url")
    if not url:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Missing url in event"}),
        }

    prob = predict(url)
    return {
        "statusCode": 200,
        "body": json.dumps({"straight_probability": prob}),
    }
