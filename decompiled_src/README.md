# CursorMagic 逆向重建源码（非原始源码）

## 说明

本目录是对 `CursorMagic.exe`（Nuitka onefile 打包的 Python 程序）逆向分析后**重建**的源码骨架，
**不是**从二进制中恢复出的原始 `.py` 文件。

### 为什么无法 1:1 还原

- 该程序使用 **Nuitka** 将 Python 编译为 C，再用 MSVC 编译为 x64 原生机器码。
- 原程序的函数体、表达式、控制流、变量名在编译后变成机器指令，二进制中**不包含**可反编译的 `.py` 源码或 `.pyc` 字节码（应用自身的 `src.*` 模块）。
- 因此：**类名/方法名/字符串常量/源文件路径可以精确恢复，但具体逻辑只能从字符串和上下文推断**。

### 每一份文件的置信度

| 内容 | 置信度 |
| --- | --- |
| 源文件路径、模块名、类名、方法名 | 高（Nuitka 符号表直接保留） |
| 字符串常量（URL、提示语、配置键） | 高 |
| 类之间关系、主要职责 | 中（依据符号与字符串推断） |
| 函数体、参数、返回值、控制流 | 低（已编译为原生代码，无法还原） |

标记约定：

- `# [重建]` 表示符号/常量来自二进制，名字可信，但逻辑为推断。
- `# [推断]` 表示该行是依据依赖、字符串、命名习惯的合理推测。
- 未标注的普通常量字符串（如 URL、错误消息）为从二进制中直接提取到的原文。

## 恢复出的真实项目结构

```
CursorMagic.py                     入口
src/
  __init__.py
  auth/
    __init__.py
    cursor_auth.py                 Cursor 认证（token 管理）
    get_email_code.py              临时邮箱收验证码 + 随机身份生成
  config/
    __init__.py
    config.py                      配置读写（config.yaml）
  core/
    __init__.py
    main.py                        核心流程 + GUI（customtkinter）
  utils/
    __init__.py
    _utils.py                      通用工具
    browser_utils.py               浏览器自动化工具（DrissionPage）
    exit_cursor.py                 关闭/结束 Cursor 进程
    logger.py                      日志
    patcher.py                     patch/机器码处理
    runtime.py                     运行时信息
```

## 关键常量（从二进制提取）

- `https://cursormagic.cursorauto.me` —— 工具自身后端
- `https://curser.zone.id/api/refresh_token_auth` —— token 刷新接口
- `https://tempmail.plus/api/mails/` / `?email=` —— 临时邮箱 API
- `https://authenticator.cursor.sh` —— Cursor 官方认证接口
- `WorkosCursorSessionToken` —— Cursor 会话 token 键名
- `machineid` —— 机器码键名
