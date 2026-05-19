FROM swr.cn-south-1.myhuaweicloud.com/ascendhub/mindie:2.3.0-300I-Duo-py311-openeuler24.03-lts


# 使用 root 权限修改文件权限
USER root

# 权限修正（安全 + 不破坏运行）
RUN cd ${MIES_INSTALL_PATH}/.. && \
    chmod 750 mindie-service mindie-service/logs mindie-service/conf && \
    chmod -R 550 mindie-service/bin mindie-service/include mindie-service/scripts && \
    chmod 550 mindie-service/lib mindie-service/lib/grpc && \
    chmod 440 mindie-service/lib/* mindie-service/lib/grpc/* && \
    chmod 640 mindie-service/conf/config.json && \
    chmod 700 mindie-service/security && \
    chmod -R 700 mindie-service/security/*

WORKDIR ${MIES_INSTALL_PATH}

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]

CMD ["./bin/mindieservice_daemon"]
