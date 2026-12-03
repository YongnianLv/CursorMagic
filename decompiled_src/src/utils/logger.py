# [重建] src/utils/logger.py
# 源文件路径：`usrc\utils\logger.py`
# 职责：日志记录（标准 logging + 可能的富文本日志查看器）。

# 二进制中相关常量：aLogger / a_LOGGER / aLOGGER_NAME / abasicConfig
# 相关消息：'富文本日志查看器' / '导出日志到文件' / '日志已成功导出' / '清除所有日志'

import logging  # [推断]

LOGGER_NAME = "CursorMagic"  # [重建] aLOGGER_NAME（名称推测）


def get_logger(name: str | None = None) -> logging.Logger:  # [重建] aget_logger
    """返回日志记录器。"""
    return logging.getLogger(name or LOGGER_NAME)


def add_stderr_logger():  # [重建] aadd_stderr_logger
    """向根 logger 添加 stderr 输出。"""
    ...


def export_log(path: str):  # [推断]
    """导出日志到文件。相关消息：'导出日志到文件' / '日志已导出到'。"""
    ...
