from datetime import datetime
import urllib3
import json
import base64
import os
import copy
import requests
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import shutil
import random
json_str = '''
{
    "model": "qwen2.5_vl_3b",
    "messages": [
        {
            "role": "system",
            "content": "你是一个图像识别专家，专门用于安放情况图片识别。"
        },
        {
            "role": "user",
            "content": [

                {
                    "type": "text",
                    "text": "识别到图中是否存在火焰，存在回答```有```,否则```无```。"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "/home/azurengine/code/HuaweiWork/images/2001912779719720960.jpg"
                    },
                    "min_pixels": 50176,
                    "max_pixels": 50176
                }
            ]
        }
    ],
    "max_tokens": 512,
    "stream": false
}
'''


json_temp = json.loads(json_str)


# file_path= '/home/azurengine/code/t-bhvir_edge/Detection/tool/eci'


url = "http://192.168.8.30:1025/v1/chat/completions"

max_delta = 0
min_delta = 100000

def request_openai(image_path:str):
    global max_delta
    global min_delta
    with open(image_path,'rb') as f:
        image_data = f.read()
        image_str = base64.b64encode(image_data).decode()
        json_value = copy.deepcopy(json_temp)
        image_url = f"data:image/jpeg;base64,{image_str}"
        json_value["messages"][1]["content"][1]["image_url"]["url"] = image_url
        f.close()
        t1 = datetime.now()
        r = requests.post(url=url,json=json_value, headers={"Content-Type": "application/json"}, stream=True)
        t2 = datetime.now()
        delta = t2 - t1
        response_json = r.json()
        # print(response_json)
        image_name = os.path.basename(image_path)


        try:
            answer = response_json["choices"][0]["message"]["content"]
        except KeyError:
            return image_name,f"{t1}",delta.total_seconds(),r.status_code,None
        
        
        p = Path(image_path)
        out_path = f"{p.parent}".replace("images","test_out_213_30_32b/images")
        out_name = ""
        if len(answer) != 1:
            out_name = f"{p.stem}_other{p.suffix}"
        else:
            out_name = f"{p.stem}_{answer}{p.suffix}"   
        os.makedirs(out_path, exist_ok=True)
        out_file = f"{out_path}/{out_name}"
        shutil.copy2(image_path,out_file)
        
        if max_delta < delta.total_seconds():
            max_delta = delta.total_seconds()
        if min_delta > delta.total_seconds():
            min_delta = delta.total_seconds()
        return out_file,r.status_code,answer,f'{delta}'
file_list = []


file_path = '/home/haoshuai/code/DH-GS2298/images'


for path, dirs, names in os.walk(file_path):
    for name in names:
        file_item = os.path.join(path, name)
        path_item = Path(file_item)
        if(path_item.suffix != '.db'):      
            file_list.append(file_item)
        pass
    pass


random.shuffle(file_list)

# image_file = "/home/haoshuai/code/DH-GS2298/images/公开数据-无火焰/1ca59d4746269b8b2b6123c381499bdc.jpg"
# r = request_openai(image_file)
# print(r)
for file_item in file_list:
    r = request_openai(file_item)
    print(r)
    # break
print(f"max_delta: {max_delta}, min_delta: {min_delta}")