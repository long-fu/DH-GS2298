
[iBMA 2.0 用户指南 40](https://support.huawei.com/enterprise/zh/doc/EDOC1100218099/734c5e95#ZH-CN_TOPIC_0000001516094830)


## 配置系统

[系统下载 openEuler 24.03 LTS](https://www.openeuler.openatom.cn/zh/download/?archive=true)

[Computing Component iDriver](https://support.huawei.com/enterprise/zh/management-software/computing-component-idriver-pid-259488843)

[openEuler 24.03 LTS安装指导](https://docs.openeuler.openatom.cn/zh/docs/24.03_LTS/docs/Installation/%E5%AE%89%E8%A3%85%E6%8C%87%E5%AF%BC.html)

[openEuler 24.03 LTS 操作系统 安装指导书（鲲鹏920处理器）01](https://support.huawei.com/enterprise/zh/doc/EDOC1100464351/70421393?idPath=23710424|251364417|251364851|254884035|259488843)


### 固件 驱动 MCU

[驱动下载](https://www.hiascend.com/hardware/firmware-drivers/community?product=2&model=17&cann=All&driver=Ascend+HDK+25.5.1)

[Atlas 中心推理卡 25.5.0 NPU驱动和固件安装指南 01](https://support.huawei.com/enterprise/zh/doc/EDOC1100540369/ccc2f08e?idPath=23710424|251366513|22892968|252309139|252823107#ZH-CN_TOPIC_0000002510324057)

[Atlas 中心推理卡 25.2.0 npu-smi 命令参考 03](https://support.huawei.com/enterprise/zh/doc/EDOC1100493495/f7f4c5e4)

MCU 升级
[Atlas 中心推理卡 25.5.0 NPU驱动和固件升级指导书 01](https://support.huawei.com/enterprise/zh/doc/EDOC1100540372/426cffd9?idPath=23710424|251366513|22892968|252309139|252823107)

## 启动容器

```sh

```

## 配置

```sh

/etc/sysconfig/network-scripts


# BOOTPROTO=static
# ONBOOT=yes
# IPADDR=192.168.1.100
# NETMASK=255.255.255.0
# GATEWAY=192.168.1.1
# DNS1=8.8.8.8

systemctl restart NetworkManager  # 或 systemctl restart network

# SELinux 拦截（欧拉默认开启）

getenforce
setenforce 0

# 开启防火墙端口
# 查看状态
systemctl status firewalld

# 永久开放端口
firewall-cmd --permanent --add-port=8000/tcp

# 重载规则
firewall-cmd --reload

# 查看开放端口
firewall-cmd --list-ports
```

## MindIE

```sh
# 启动容器
docker run -it -d --shm-size=5g \
    --name mindie-env \
    --device=/dev/davinci_manager:rwm \
    --device=/dev/hisi_hdc:rwm \
    --device=/dev/devmm_svm:rwm \
    --device=/dev/davinci0:rwm \
    --device=/dev/davinci1:rwm \
    --device=/dev/davinci2:rwm \
    --device=/dev/davinci3:rwm \    
    -v /usr/local/Ascend/driver:/usr/local/Ascend/driver:ro \
    -v /usr/local/Ascend/firmware/:/usr/local/Ascend/firmware:ro \
    -v /usr/local/sbin:/usr/local/sbin:ro \
    -v /home/haoshuai/weights:/data-weights:ro \
    swr.cn-south-1.myhuaweicloud.com/ascendhub/mindie:2.3.0-300I-Duo-py311-openeuler24.03-lts bash

# 容器中
cd $MIES_INSTALL_PATH/..

chmod 750 mindie-service
chmod -R 550 mindie-service/bin
chmod 550 mindie-service/lib
chmod 440 mindie-service/lib/*
chmod 550 mindie-service/lib/grpc
chmod 440 mindie-service/lib/grpc/*
chmod -R 550 mindie-service/include
chmod -R 550 mindie-service/scripts
chmod 750 mindie-service/logs
chmod 750 mindie-service/conf
chmod 640 mindie-service/conf/config.json
chmod 700 mindie-service/security
chmod -R 700 mindie-service/security/*

source /usr/local/Ascend/cann/set_env.sh                                 # CANN
source /usr/local/Ascend/nnal/atb/set_env.sh                                       # ATB
source /usr/local/Ascend/atb-models/set_env.sh                                # ATB Models

cd $MIES_INSTALL_PATH/conf/
vim config.json

cd $MIES_INSTALL_PATH
source set_env.sh
export MINDIE_LOG_TO_STDOUT="true"
./bin/mindieservice_daemon
```

## VLLM ascend

```sh
# 启动容器
export IMAGE=quay.io/ascend/vllm-ascend:v0.15.0rc1-310p-openeuler

docker run --rm \
--name vllm-ascend \
--shm-size=5g \
--net=host \
--device /dev/davinci0 \
--device /dev/davinci1 \
--device /dev/davinci2 \
--device /dev/davinci3 \
--device /dev/davinci_manager \
--device /dev/devmm_svm \
--device /dev/hisi_hdc \
-v /usr/local/dcmi:/usr/local/dcmi \
-v /usr/local/bin/npu-smi:/usr/local/bin/npu-smi \
-v /usr/local/Ascend/driver/lib64/:/usr/local/Ascend/driver/lib64/ \
-v /usr/local/Ascend/driver/version.info:/usr/local/Ascend/driver/version.info \
-v /etc/ascend_install.info:/etc/ascend_install.info \
-v /root/.cache:/root/.cache \
-v /home/haoshuai/weights:/data-weights:ro \
-it $IMAGE bash

# 启动服务器
#!/bin/sh
# if os is Ubuntu
apt update
apt install libjemalloc2 
# if os is openEuler
yum update
yum install jemalloc
# Add the LD_PRELOAD environment variable
if [ -f /usr/lib/aarch64-linux-gnu/libjemalloc.so.2 ]; then
    # On Ubuntu, first install with `apt install libjemalloc2`
    export LD_PRELOAD=/usr/lib/aarch64-linux-gnu/libjemalloc.so.2:$LD_PRELOAD
elif [ -f /usr/lib64/libjemalloc.so.2 ]; then
    # On openEuler, first install with `yum install jemalloc`
    export LD_PRELOAD=/usr/lib64/libjemalloc.so.2:$LD_PRELOAD
fi
# Enable the AIVector core to directly schedule ROCE communication
export HCCL_OP_EXPANSION_MODE="AIV"
# Set vLLM to Engine V1
export VLLM_USE_V1=1

vllm serve Qwen2.5-VL-7B-Instruct \
    --host 0.0.0.0 \
    --port 8000 \
    --async-scheduling \
    --tensor-parallel-size 4 \
    --max-model-len 30000 \
    --max-num-batched-tokens 50000 \
    --max-num-seqs 30 \
    --no-enable-prefix-caching \
    --trust-remote-code \
    --dtype bfloat16
```

./bin/mindieservice_daemon
Qwen3-32B
git+https://github.com/huggingface/transformers.git
numpy==1.25.0
pip install git+https://github.com/huggingface/transformers.git

pip install numpy==1.25.0 -i  https://pypi.tuna.tsinghua.edu.cn/simple/

pip download \
numpy==1.25.0 \
-d packages \
-i https://pypi.tuna.tsinghua.edu.cn/simple

pip download \
"git+https://github.com/huggingface/transformers.git" \
-d packages \
-i https://pypi.tuna.tsinghua.edu.cn/simple

pip download --python-version 310 \
-r requirements.txt\
-d offline_packages \
-i https://pypi.tuna.tsinghua.edu.cn/simple

pip install --no-index --find-links=. numpy==1.25.0 transformers