
```sh

modelscope download --model Qwen/Qwen2.5-VL-7B-Instruct --local_dir ./Qwen2.5-VL-7B-Instruct
modelscope download --model Qwen/Qwen2.5-VL-32B-Instruct --local_dir ./Qwen2.5-VL-32B-Instruct
modelscope download --model OpenBMB/MiniCPM-V-2_6 --local_dir ./MiniCPM-V-2_6
modelscope download --model OpenGVLab/InternVL2_5-38B --local_dir ./InternVL2_5-38B
modelscope download --model Qwen/Qwen3.5-27B --local_dir ./Qwen3.5-27B
modelscope download --model Qwen/Qwen3-32B --local_dir ./Qwen3-32B
modelscope download --model OpenBMB/MiniCPM-V-4_5 --local_dir ./MiniCPM-V-4_5
modelscope download --model Qwen/Qwen3-VL-4B-Instruct --local_dir ./Qwen3-VL-4B-Instruct
modelscope download --model Qwen/Qwen3-VL-8B-Instruct --local_dir ./Qwen3-VL-8B-Instruct
modelscope download --model OpenBMB/MiniCPM4-8B --local_dir ./MiniCPM4-8B
modelscope download --model Qwen/Qwen2.5-72B-Instruct  --local_dir ./Qwen2.5-72B-Instruct
modelscope download --model ZhipuAI/GLM-4.6V-FP8 --local_dir ./GLM-4.6V-FP8
modelscope download --model Qwen/Qwen3-235B-A22B-GPTQ-Int4  --local_dir ./Qwen3-235B-A22B-GPTQ-Int4

modelscope download --model Qwen/Qwen3-235B-A22B-FP8  --local_dir ./Qwen3-235B-A22B-FP8
modelscope download --model tclf90/MiniMax-M2.5-AWQ  --local_dir ./MiniMax-M2.5-AWQ


modelscope download --model Qwen/Qwen3.6-35B-A3B-FP8 --local_dir ./Qwen3.6-35B-A3B-FP8
modelscope download --model Qwen/Qwen3.6-35B-A3B --local_dir ./Qwen3.6-35B-A3B
modelscope download --model Qwen/Qwen3.6-27B --local_dir ./Qwen3.6-27B


Admin123@dh

# rsync [选项] 源文件 目标文件
rsync -avz --progress --stats --info=progress2 --partial root@192.168.1.118:/home/haoshuai/weights/Qwen3-VL-4B-Instruct/ ./Qwen3-VL-4B-Instruct/ 


rsync -avz --progress --stats --info=progress2 --partial root@192.168.8.31:/home/haoshuai/weights/Qwen2.5-VL-32B-Instruct/ ./Qwen2.5-VLA-32B-Instruct/ 
rsync -avz --progress --stats --info=progress2 --partial root@192.168.1.118:/home/haoshuai/weights/InternVL2_5-38B/ ./InternVL2_5-38B/ 
rsync -avz --progress --stats --info=progress2 --partial root@192.168.1.118:/home/haoshuai/weights/MiniCPM-V-2_6/ ./MiniCPM-V-2_6/

rsync -avz --progress --stats --info=progress2 --partial root@192.168.1.118:/home/haoshuai/dtk26.04-vllm015.tar .


rsync -avz --progress --stats --info=progress2 --partial root@192.168.1.118:/home/haoshuai/weights/Qwen3.6-27B/ ./Qwen3.6-27B/ 
rsync -avz --progress --stats --info=progress2 --partial root@192.168.1.118:/home/haoshuai/weights/Qwen3.6-35B-A3B/ ./Qwen3.6-35B-A3B/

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
```
