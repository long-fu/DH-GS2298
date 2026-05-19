#!/bin/bash

set -x

# 错误捕获函数
log_error() {
    echo "[ERROR] command failed at line $1"
}

trap 'log_error $LINENO' ERR

MIES_INSTALL_PATH=/usr/local/Ascend/mindie/latest/mindie-service

source /usr/local/Ascend/cann/set_env.sh
source /usr/local/Ascend/nnal/atb/set_env.sh
source /usr/local/Ascend/atb-models/set_env.sh
source ${MIES_INSTALL_PATH}/set_env.sh

cat /usr/local/Ascend/mindie/2.3.0/mindie-service/conf/config.json

cd $MIES_INSTALL_PATH

exec "$@"