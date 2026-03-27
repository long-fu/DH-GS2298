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
import logging

MAX_CONCURRENT = 21

logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s',
                    handlers=[logging.FileHandler(f"300Iduo-qwen2.5-vl-7b-{MAX_CONCURRENT}c.log"), logging.StreamHandler()])

logger = logging.getLogger(__name__)

json_str = '''
{
    "model": "Qwen2.5-VL-32B-Instruct",
    "messages": [
        {
            "role": "user",
            "content": [

                {
                    "type": "text",
                    "text": "帮我描述一下这张图片的内容。"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "/home/azurengine/code/HuaweiWork/images/2001912779719720960.jpg"
                    }
                }
            ]
        }
    ],
    "stream": false
}
'''


json_temp = json.loads(json_str)


# file_path= '/home/azurengine/code/t-bhvir_edge/Detection/tool/eci'


url = "http://192.168.8.31:1025/v1/chat/completions"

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
        json_value["messages"][0]["content"][1]["image_url"]["url"] = image_url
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
            return image_path,f"{t1}",delta.total_seconds(),r.status_code,None
        
        
        p = Path(image_path)
        out_path = f"{p.parent}".replace("20260121","300-iduo-qwen2.5-vl-7b_out")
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
        return out_file,r.status_code,answer,f'{t1}',f'{delta.total_seconds()}'

image_file = "/home/haoshuai/code/DH-GS2298/anselmo7511-squirrel-9749860_1280.jpg"
r = request_openai(image_file)
print(r)