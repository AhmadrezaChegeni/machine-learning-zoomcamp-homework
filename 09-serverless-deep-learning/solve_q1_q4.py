from io import BytesIO
from pathlib import Path
from urllib import request
import numpy as np
import onnxruntime as ort
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "hair_classifier_v1.onnx"
SAMPLE_PATH = BASE_DIR / "sample.jpeg"
SAMPLE_URL = "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg"

MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32).reshape(3, 1, 1)
STD = np.array([0.229, 0.224, 0.225], dtype=np.float32).reshape(3, 1, 1)


def download_image(url: str) -> Image.Image:
    with request.urlopen(url) as resp:
        return Image.open(BytesIO(resp.read()))


def prepare_image(img: Image.Image, target_size=(200, 200)) -> np.ndarray:
    if img.mode != "RGB":
        img = img.convert("RGB")
    img = img.resize(target_size, Image.Resampling.BILINEAR)
    arr = np.asarray(img, dtype=np.float32) / 255.0
    chw = np.transpose(arr, (2, 0, 1))
    chw = (chw - MEAN) / STD
    return np.expand_dims(chw, axis=0).astype(np.float32)


def main() -> None:
    session = ort.InferenceSession(
        str(MODEL_PATH),
        providers=["CPUExecutionProvider"],
    )

    inputs = [(i.name, i.shape, i.type) for i in session.get_inputs()]
    outputs = [(o.name, o.shape, o.type) for o in session.get_outputs()]

    print("Q1 - Output node names:", [o[0] for o in outputs])
    print("Inputs:", inputs)
    print("Outputs:", outputs)
    print("Q2 - Target size: 200x200")

    img = Image.open(SAMPLE_PATH) if SAMPLE_PATH.exists() else download_image(SAMPLE_URL)
    tensor = prepare_image(img, target_size=(200, 200))

    q3_val = float(tensor[0, 0, 0, 0])
    print("Q3 - tensor[0, 0, 0, 0] (rounded to 3 decimals):", round(q3_val, 3))

    out_name = outputs[0][0]
    in_name = inputs[0][0]
    raw_out = session.run([out_name], {in_name: tensor})[0]
    raw_val = float(np.squeeze(raw_out))
    prob = raw_val if 0.0 <= raw_val <= 1.0 else float(1.0 / (1.0 + np.exp(-raw_val)))

    print("Raw model output:", raw_val)
    print("Q4 - probability (rounded to 3 decimals):", round(prob, 3))


if __name__ == "__main__":
    main()
