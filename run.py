import requests
import json

# 替换成你的 API Key
import requests
import base64

API_KEY = "sk-xxxx"

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def chat_v1(image_path:str):


    base64_image = encode_image(image_path)

    url = "http://192.168.8.30:1025/v1/chat/completions"

    # headers = {
    #     "Content-Type": "application/json",
    #     "Authorization": f"Bearer {API_KEY}"
    # }
    
    headers = {
        "Content-Type": "application/json"
    }
    # "识别图中仅有一人回答```有```，否则回答```无```"
    data = {
        "model": "qwen2.5_vl_3b",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "识别图中仅有一人回答```有```，否则回答```无```"},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    print(response.json()["choices"][0]["message"]["content"])    
    pass