import os
import time
import base64
import requests

API_KEY = "sk-xxxx"
IMAGE_DIR = "./test/256_ObjectCategories/001.ak47"
MODEL = "qwen2.5_vl_3b"

url = "http://192.168.8.30:1025/v1/chat/completions"

# headers = {
#     "Content-Type": "application/json",
#     "Authorization": f"Bearer {API_KEY}"
# }
prompt_str = "识别图中仅有一人回答```有```，否则回答```无```"
headers = {
    "Content-Type": "application/json"
}

def encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def process_image(image_path):
    

    base64_image = encode_image(image_path)

    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": f"{prompt_str}"},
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
    start = time.time()
    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    end = time.time()
    cost = end - start

    if "choices" in result:
        print(f"\n📷 {os.path.basename(image_path)}")
        print("结果:", result["choices"][0]["message"]["content"])
        print(f"耗时: {cost:.2f} 秒")
    else:
        print("错误:", result)

    return cost


def main():
    total_start = time.time()
    total_cost = 0
    image_files = []
    for file in os.listdir(IMAGE_DIR):
        if file.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            path = os.path.join(IMAGE_DIR, file)
            image_files.append(path)
            total_cost += process_image(path)

    total_end = time.time()
    print("\n======================")
    print(f"请求总次数: {len(image_files)}")
    print(f"总接口耗时: {total_cost:.2f} 秒")
    print(f"接口平均耗时: { total_cost / len(image_files):.2f} 秒")
    print(f"程序总耗时: {total_end - total_start:.2f} 秒")

# ======================
# 请求总次数: 112
# 总接口耗时: 85.14 秒
# 接口平均耗时: 0.76 秒
# 程序总耗时: 85.21 秒

if __name__ == "__main__":
    main()