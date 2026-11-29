# 第三方组件

本工具调用 esptool 完成串口烧录，使用 Python / Tkinter 提供桌面界面，并由 PyInstaller 打包。各组件版权归原作者所有；本项目的 GPL 许可不替代第三方组件自己的许可。

| 组件 | 来源 |
| --- | --- |
| esptool 4.11.0（GPL-2.0-or-later） | https://github.com/espressif/esptool/tree/v4.11.0 |
| Python 3.11 / Tkinter | https://www.python.org/ |
| Tcl / Tk | https://www.tcl.tk/ |
| pyserial | https://github.com/pyserial/pyserial |
| PyInstaller（GPL，含 bootloader 分发例外） | https://pyinstaller.org/ |

其他依赖的具体版本列于 `requirements-lock.txt`。构建时，`package_release.py` 从已安装组件的发行元数据中收集版权和许可文本，放入便携包的 `third_party/`。包中还包含对应 esptool Python 源码以及组件元数据，用于查阅来源和许可。

Python 自带许可和 Tcl / Tk 许可也会一并收集。重新分发时请保留许可文件和源码目录。
Tcl 备用许可文本来自 https://github.com/tcltk/tcl/blob/core-8-6-12/license.terms 。
