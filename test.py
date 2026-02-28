import base64
import requests
import os

# def img_to_base64(path):
#     with open(path, "rb") as f:
#         return base64.b64encode(f.read()).decode()

# image_base64 = img_to_base64("test.jpg")

payload = {
    "model": "qwen25vl_7b",
    "messages": [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "请描述这张图片的内容。"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20241022/emyrja/dog_and_girl.jpeg"
                    }
                }
            ]
        }
    ]
}

resp = requests.post(
    "http://192.168.8.30:1025/v1/chat/completions",
    headers={
        "Content-Type": "application/json"
    },
    json=payload,
    timeout=30
)
print(resp.status_code)



# resp.raise_for_status()
# print(resp.json()["output_text"])
