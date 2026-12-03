# [重建] 入口文件 CursorMagic.py
# 二进制中保留的符号：`uCursorMagic.py`、`u<module __parents_main__>`、`uspawn_main`
# 推断：主入口负责启动 GUI 主循环。

from src.core.main import CursorProUI  # [推断]


def main() -> None:  # [推断]
    app = CursorProUI()
    app.run()


if __name__ == "__main__":  # [推断]
    main()
