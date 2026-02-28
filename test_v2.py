import os
import time
import base64
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import shutil
import random

API_KEY = "sk-xxxx"
IMAGE_DIR = "./images"
MODEL = "qwen2.5_vl_3b"

url = "http://192.168.8.30:1025/v1/chat/completions"

MAX_WORKERS = 20

prompt_str = "识别图中是否存在火焰，如果存在回答```有```，如果不存在回答```无```"

# headers = {
#     "Content-Type": "application/json",
#     "Authorization": f"Bearer {API_KEY}"
# }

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
    # print(f"正在处理: {os.path.basename(image_path)}")
    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    cost = time.time() - start

    return os.path.basename(image_path), result, cost


def main():
    total_start = time.time()
    total_cost = 0

    # image_files = [
    #     os.path.join(IMAGE_DIR, f)
    #     for f in os.listdir(IMAGE_DIR)
    #     if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
    # ]
    image_files = []
    for path, dirs, names in os.walk(IMAGE_DIR):
        for name in names:
            file_item = os.path.join(path, name)
            path_item = Path(file_item)
            if(path_item.suffix != '.db'):      
                image_files.append(file_item)
            pass
        pass


    random.shuffle(image_files)
    len_files = len(image_files)
    print(f"找到 {len_files} 张图片，开始处理...")
    
    two_d = [image_files[i:i+MAX_WORKERS] for i in range(0, len(image_files), MAX_WORKERS)]
    for batch in two_d:
        # print(batch)
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = [executor.submit(process_image, f) for f in batch]

            for future in as_completed(futures):
                filename, result, cost = future.result()
                total_cost += cost

                print(f"\n📷 {filename}")
                if "choices" in result:
                    print("结果:", result["choices"][0]["message"]["content"])
                else:
                    print("错误:", result)

                print(f"耗时: {cost:.2f} 秒")

    total_end = time.time()

    print("\n======================")
    print(f"请求总次数: {len(image_files)}")
    print(f"接口累计耗时: {total_cost:.2f} 秒")
    print(f"接口平均耗时: { total_cost / len(image_files):.2f} 秒")
    print(f"程序总耗时: {total_end - total_start:.2f} 秒")
    

# 5 ======================
# 请求总次数: 112
# 接口累计耗时: 517.21 秒
# 接口平均耗时: 4.62 秒
# 程序总耗时: 52.59 秒


# 10 ======================
# 请求总次数: 452
# 接口累计耗时: 4462.99 秒
# 接口平均耗时: 9.87 秒
# 程序总耗时: 448.63 秒

# 20 ======================
# 请求总次数: 452
# 接口累计耗时: 8729.06 秒
# 接口平均耗时: 19.31 秒
# 程序总耗时: 442.64 秒

if __name__ == "__main__":
    main()