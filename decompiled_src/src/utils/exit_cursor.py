# [重建] src/utils/exit_cursor.py
# 源文件路径：`usrc\utils\exit_cursor.py`
# 职责：查找并结束 Cursor 进程（改完机器码后退出 Cursor 使其生效）。

# 二进制中保留的符号：
#   aExitCursor / aexit_cursor / acursor_processes / akill / aproc_kill
#   aGetWindowThreadProcessId / aprocess_id / aprocess_thread
# 相关消息：'温和地关闭' / '强制退出程序' / '以下进程未能在规定时间内关闭' / '进程已正常关闭'

import psutil  # [推断]（依赖清单中有 psutil）
import ctypes  # [推断]


class ExitCursor:
    """关闭/结束 Cursor 相关进程。"""

    CURSOR_PROCESS_NAMES = ["Cursor.exe", "cursor.exe"]  # [重建] acursor_processes / ucursor.exe

    def __init__(self):  # [推断]
        ...

    def find_cursor_processes(self):  # [推断]
        """查找运行中的 Cursor 进程。"""
        ...

    def kill(self, pid: int):  # [重建] akill
        """结束指定进程。"""
        ...

    def proc_kill(self, proc) -> None:  # [重建] aproc_kill
        ...

    def exit_cursor(self, graceful: bool = True):  # [重建] aexit_cursor
        """温和地关闭 Cursor；失败则强制结束。"""
        ...
