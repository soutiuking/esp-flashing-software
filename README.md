# ESP32 简易烧录工具

Windows 中文图形界面，通过串口烧录 ESP32 的 `.bin` 固件。选串口、选文件、点击开始，无需输入命令。

## 下载即用

**[下载 Windows 64 位便携版 v1.0.0](downloads/ESP32-Flasher-Windows-x64-v1.0.0.zip?raw=true)**

适用于 Windows 10 / 11 64 位。下载后右键“全部解压”，双击 `ESP32烧录工具.exe`。无需安装 Python、ESP-IDF 或 VS Code，可离线使用。便携包同时附有源码、依赖版本和第三方许可。

## 如何烧录

1. 用 USB **数据线**连接开发板，打开工具，点击“刷新”并选择对应串口。
2. 点击“添加 bin”，选择固件，并填写固件说明中指定的烧录地址。
3. 点击“开始烧录”，等待写入及校验完成。进度和错误会显示在窗口下方。

如果拿到的是 ESP-IDF 编译目录，推荐点击“导入烧录配置”，选择其中的 `flasher_args.json`。工具会自动读取全部 bin、地址、芯片及 Flash 参数；配置引用的文件需保持原来的相对位置。

| 固件形式 | 常见地址 | 说明 |
| --- | --- | --- |
| 应用程序 bin | `0x10000` | 空白芯片通常还需要对应 bootloader 和分区表 |
| 从零地址合并的完整 bin | `0x0` | 包含 bootloader、分区表和应用；合并时的起始地址必须确认为 0 |
| ESP-IDF `flasher_args.json` | 自动读取 | 优先采用，避免手动填写多份文件的地址 |

以上地址并非对所有固件通用，必须以提供该固件的工程说明为准。工具接受 **bin**；Intel HEX 文件不能直接改名后使用。

## 功能

- 自动列出本机串口，常用烧录速度可选。
- 单个或多个 bin 文件，支持修改地址。
- 导入 ESP-IDF `flasher_args.json`。
- 自动识别芯片，或手动选择 ESP32 / S2 / S3 / C2 / C3 / C6 / H2 / P4。
- 检查文件是否存在、地址对齐、容量和写入区域重叠。
- 显示 esptool 日志、当前文件进度、校验结果，并支持取消。

`auto` 表示自动识别芯片；Flash 参数的 `keep` 表示保留固件参数。多文件烧录的进度按当前文件显示，切换文件时会重新开始，全部完成后才显示成功。

## 常见问题

| 情况 | 处理方法 |
| --- | --- |
| 找不到串口 | 检查 USB 数据线、接口及开发板驱动，然后刷新。CH340 / CP210x 等可能需要对应厂商驱动 |
| 串口被占用 | 关闭串口监视器或其他串口软件 |
| 一直 Connecting | 按住 BOOT，短按 RESET / EN，再松开 BOOT |
| 写入不稳定 | 将速度降为 `115200`，换较短的数据线 |
| 取消或断电 | 可能留下不完整固件，重新完整烧录 |
| 烧录成功但无法启动 | 核对芯片、PSRAM 型号、固件版本和地址，必要时短按 RESET / EN |

不提供全片擦除、加密烧录或 eFuse 操作。写入所选 Flash 区域时仍会擦除对应扇区；完整合并 bin 的填充范围也会被写入，可能覆盖旧设置。

## 从源码运行和构建

需要 Windows、Python 3.11（包含 Tk）及 Git。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe esp32_flasher.py
```

在项目目录运行构建脚本，会依次安装依赖、测试、打包 exe 和生成便携 ZIP：

```powershell
.\build.ps1
```

已准备好独立 Python 环境时，可通过 `-PythonExe` 指定该环境的 Python 路径。构建输出 exe 位于 `dist/`，便携包和 SHA-256 位于 `downloads/`。首次构建需要网络下载依赖。

GitHub Actions 会在推送或 PR 时运行测试并生成 Windows 构建产物；可在 Actions 对应任务的 Artifacts 中下载。手动触发也受支持。

| 文件 | 用途 |
| --- | --- |
| `esp32_flasher.py` | 图形界面、串口列表、烧录子进程和进度 |
| `flasher_core.py` | 参数校验、配置读取和命令参数生成 |
| `test_flasher.py` | 文件、地址、重叠及配置导入测试 |
| `build.ps1` | Windows 一键构建 |
| `package_release.py` | 便携 ZIP、源码及第三方许可打包 |
| `requirements-lock.txt` | 本次构建使用的依赖版本 |
| `downloads/` | 已验证的 Windows 便携版 |

## 验证和许可

已在本机检查界面启动、7 项参数校验测试、ESP-IDF 配置导入，以及打包 exe 的子进程输出和错误退出状态。真正的串口写入、自动复位和驱动兼容性需要连接实物验证。

本项目基于 esptool 4.11.0，按 **GPL-2.0-or-later** 分发，完整许可见 [LICENSE](LICENSE)。第三方组件及来源见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。便携包包含本项目源码、所用 esptool 源码及第三方许可文件。
