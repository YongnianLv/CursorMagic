# CursorMagic — 逆向分析重建源码

本仓库是对 `CursorMagic.exe`（Nuitka onefile 打包的 Python 程序）做静态逆向分析后，
**人工重建的源码骨架**，用于记录其模块划分、类/方法符号、字符串常量与依赖关系。

> **这不是原始源码。** 原程序经 Nuitka 编译为原生机器码，函数体与控制流无法还原，
> 重建文件中标注了每个符号的置信度（`[重建]` / `[推断]`）。

- 详细的还原说明、置信度表格、文件清单见 [`decompiled_src/README.md`](decompiled_src/README.md)
- 仅提交重建源码；`extracted/`（65MB 解包产物）、字符串转储与二进制文件均已在 `.gitignore` 中排除

## 目录

```
decompiled_src/
  CursorMagic.py        入口
  README.md             还原说明（置信度、常量、结构）
  src/
    auth/               Cursor 认证、临时邮箱验证码
    config/             配置读写（config.yaml）
    core/               核心流程 + GUI（customtkinter）
    utils/              浏览器自动化、进程、patch、日志、运行时
```

## 用途声明

仅供个人学习与安全研究，用于理解第三方闭源程序的模块结构。
不提供可运行实现（函数体为空 `...`），不得用于绕过任何服务的授权、注册或计费机制。
