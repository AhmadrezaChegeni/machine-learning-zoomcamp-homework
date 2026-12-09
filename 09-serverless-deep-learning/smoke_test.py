import json
from lambda_function import lambda_handler

event = {"url": "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg"}
response = lambda_handler(event, None)
print("Status:", response["statusCode"])
body = json.loads(response["body"])
print("straight_probability:", round(float(body["straight_probability"]), 3))
