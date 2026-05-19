#!/bin/bash
# docker run -it -d \
#   --name mindie-run \
#   --shm-size=5g \
#   --device=/dev/davinci_manager \
#   --device=/dev/hisi_hdc \
#   --device=/dev/devmm_svm \
#   --device=/dev/davinci0 \
#   --device=/dev/davinci1 \
#   --device=/dev/davinci2 \
#   --device=/dev/davinci3 \
#   -v /usr/local/Ascend/driver:/usr/local/Ascend/driver:ro \
#   -v /usr/local/Ascend/firmware:/usr/local/Ascend/firmware:ro \
#   -v /home/haoshuai/weights:/data-weights:ro \
#   -v /home/haoshuai/docker_images/conf:/usr/local/Ascend/mindie/latest/mindie-service/conf:ro \
#   mindie-service:test \
#   /bin/bash -c "./bin/mindieservice_daemon 2>&1 | tee output.log"

# docker run -it -u root \
#     --net=host \
#     ubuntu:20.04 bash
    

docker run -itd -u root --shm-size=5g \
    --net=host \
    --ipc=host \
    --init \
    --device=/dev/davinci_manager:rwm \
    --device=/dev/hisi_hdc:rwm \
    --device=/dev/devmm_svm:rwm \
    --device=/dev/davinci0:rwm \
    --device=/dev/davinci1:rwm \
    --device=/dev/davinci2:rwm \
    --device=/dev/davinci3:rwm \
    --health-cmd="curl -f http://127.0.0.2:1026/v2/health/ready || exit 1" \
    --health-interval=5s \
    --health-timeout=2s \
    --health-retries=3 \
    -v /usr/local/Ascend/driver:/usr/local/Ascend/driver:ro \
    -v /usr/local/Ascend/firmware/:/usr/local/Ascend/firmware:ro \
    -v /usr/local/sbin:/usr/local/sbin:ro \
    -v /home/haoshuai/docker_images/security:/usr/local/Ascend/mindie/latest/mindie-service/security:ro \
    -v /home/haoshuai/docker_images/logs:/root/mindie \
    -v /home/haoshuai/docker_images/conf:/usr/local/Ascend/mindie/latest/mindie-service/conf:ro \
    -v /home/haoshuai/weights:/data-weights:ro \
    -w /usr/local/Ascend/mindie/latest/mindie-service \
    -e MINDIE_LOG_TO_STDOUT=1 \
    mindie-service:2.3.0 \
    ./bin/mindieservice_daemon
    