
[iBMA 2.0 用户指南 40](https://support.huawei.com/enterprise/zh/doc/EDOC1100218099/734c5e95#ZH-CN_TOPIC_0000001516094830)


## 配置系统

[系统下载 openEuler 24.03 LTS](https://www.openeuler.openatom.cn/zh/download/?archive=true)
[Computing Component iDriver](https://support.huawei.com/enterprise/zh/management-software/computing-component-idriver-pid-259488843)
[openEuler 24.03 LTS安装指导](https://docs.openeuler.openatom.cn/zh/docs/24.03_LTS/docs/Installation/%E5%AE%89%E8%A3%85%E6%8C%87%E5%AF%BC.html)
[openEuler 24.03 LTS 操作系统 安装指导书（鲲鹏920处理器）01](https://support.huawei.com/enterprise/zh/doc/EDOC1100464351/70421393?idPath=23710424|251364417|251364851|254884035|259488843)

### 固件 驱动 MCU

[Atlas 中心推理卡 25.5.0 NPU驱动和固件安装指南 01](https://support.huawei.com/enterprise/zh/doc/EDOC1100540369/ccc2f08e?idPath=23710424|251366513|22892968|252309139|252823107#ZH-CN_TOPIC_0000002510324057)
[Atlas 中心推理卡 25.2.0 npu-smi 命令参考 03](https://support.huawei.com/enterprise/zh/doc/EDOC1100493495/f7f4c5e4)

MCU 升级
[Atlas 中心推理卡 25.5.0 NPU驱动和固件升级指导书 01](https://support.huawei.com/enterprise/zh/doc/EDOC1100540372/426cffd9?idPath=23710424|251366513|22892968|252309139|252823107)

## 启动容器

```sh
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
```

## 配置

```sh
# SELinux 拦截（欧拉默认开启）

getenforce
setenforce 0

# 开启防火墙端口
# 查看状态
systemctl status firewalld

# 永久开放端口
firewall-cmd --permanent --add-port=8080/tcp

# 重载规则
firewall-cmd --reload

# 查看开放端口
firewall-cmd --list-ports
```

```sh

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



./bin/mindieservice_daemon
```