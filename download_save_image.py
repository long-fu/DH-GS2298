import paramiko
import os
import time
import logging
from logging.handlers import TimedRotatingFileHandler

REMOTE_DIR = "/remote/data"
LOCAL_BASE = "./download"
HOST_FILE = "hosts.txt"

LIMIT_SPEED = 200  # KB/s
MAX_RETRY = 3
LOG_DIR = "./logs"


# ================= 日志 =================
def get_logger(ip):
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

    logger = logging.getLogger(ip)
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    log_file = os.path.join(LOG_DIR, f"download_{ip}.log")

    handler = TimedRotatingFileHandler(
        log_file, when="midnight", backupCount=7, encoding="utf-8"
    )

    console = logging.StreamHandler()

    fmt = logging.Formatter(
        "%(asctime)s [%(levelname)s] [%(name)s] %(message)s"
    )

    handler.setFormatter(fmt)
    console.setFormatter(fmt)

    logger.addHandler(handler)
    logger.addHandler(console)

    return logger


# ================= 限速 =================
def limit_speed(start_time, transferred):
    if LIMIT_SPEED <= 0:
        return
    expected = transferred / (LIMIT_SPEED * 1024)
    actual = time.time() - start_time
    if expected > actual:
        time.sleep(expected - actual)


# ================= 下载文件（带重试+断点） =================
def download_file(sftp, remote_path, local_path, logger, stats):
    for attempt in range(1, MAX_RETRY + 1):
        try:
            remote_size = sftp.stat(remote_path).st_size
            break
        except Exception as e:
            if attempt == MAX_RETRY:
                logger.error(f"[获取失败] {remote_path}, err={e}")
                stats["fail"] += 1
                return
            time.sleep(1)

    local_size = 0
    if os.path.exists(local_path):
        local_size = os.path.getsize(local_path)

    if local_size == remote_size:
        logger.info(f"[跳过] {remote_path}")
        stats["skip"] += 1
        return

    for attempt in range(1, MAX_RETRY + 1):
        try:
            logger.info(f"[下载] {remote_path} ({local_size}/{remote_size})")

            with sftp.open(remote_path, "rb") as rf:
                rf.seek(local_size)

                with open(local_path, "ab") as lf:
                    transferred = local_size
                    start = time.time()

                    while True:
                        data = rf.read(32768)
                        if not data:
                            break

                        lf.write(data)
                        transferred += len(data)

                        limit_speed(start, transferred)

            logger.info(f"[完成] {remote_path}")
            stats["success"] += 1
            stats["bytes"] += remote_size
            return

        except Exception as e:
            logger.warning(f"[重试 {attempt}] {remote_path}, err={e}")
            time.sleep(2)

    logger.error(f"[失败] {remote_path}")
    stats["fail"] += 1


# ================= 递归目录 =================
def download_dir(sftp, remote_dir, local_dir, logger, stats):
    if not os.path.exists(local_dir):
        os.makedirs(local_dir)

    try:
        items = sftp.listdir_attr(remote_dir)
    except Exception as e:
        logger.error(f"[目录失败] {remote_dir}, err={e}")
        return

    for item in items:
        remote_path = remote_dir + "/" + item.filename
        local_path = os.path.join(local_dir, item.filename)

        if item.st_mode & 0o40000:
            download_dir(sftp, remote_path, local_path, logger, stats)
        else:
            stats["total"] += 1
            download_file(sftp, remote_path, local_path, logger, stats)


# ================= 主机处理 =================
def process_host(ip, user, pwd):
    logger = get_logger(ip)

    stats = {
        "total": 0,
        "success": 0,
        "fail": 0,
        "skip": 0,
        "bytes": 0
    }

    logger.info(f"===== 开始 {ip} =====")

    for attempt in range(1, MAX_RETRY + 1):
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

            ssh.connect(ip, username=user, password=pwd, timeout=10)

            sftp = ssh.open_sftp()

            local_dir = os.path.join(LOCAL_BASE, ip)
            download_dir(sftp, REMOTE_DIR, local_dir, logger, stats)

            sftp.close()
            ssh.close()

            break

        except Exception as e:
            logger.warning(f"[连接重试 {attempt}] {ip}, err={e}")
            time.sleep(2)

    logger.info(f"===== 完成 {ip} =====")
    logger.info(
        f"[统计] 总数={stats['total']} 成功={stats['success']} "
        f"失败={stats['fail']} 跳过={stats['skip']} "
        f"流量={stats['bytes']/1024/1024:.2f}MB"
    )


# ================= 读取 hosts =================
def load_hosts(path):
    hosts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            ip, user, pwd = line.split(",")
            hosts.append((ip, user, pwd))
    return hosts


# ================= 主函数 =================
def main():
    hosts = load_hosts(HOST_FILE)

    for ip, user, pwd in hosts:
        process_host(ip, user, pwd)

    print("全部完成")


if __name__ == "__main__":
    main()