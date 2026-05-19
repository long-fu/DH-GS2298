import base64
import requests
import os

# def img_to_base64(path):
#     with open(path, "rb") as f:
#         return base64.b64encode(f.read()).decode()

# image_base64 = img_to_base64("test.jpg")

payload = {
    "model": "Qwen2.5-VL-32B-Instruct",
    "messages": [
        {
            "role": "user",
            "content": "你好，你是什么模型"
        }
    ]
}

resp = requests.post(
    "http://192.168.1.118:1025/v1/chat/completions",
    headers={
        "Content-Type": "application/json"
    },
    json=payload,
    timeout=30
)
print(resp.status_code,resp.text)



# resp.raise_for_status()
# print(resp.json()["output_text"])
