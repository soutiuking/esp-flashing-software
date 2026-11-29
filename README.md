# ESP32 简易烧录工具

一个 Windows 中文桌面工具，用 USB 串口将 `.bin` 固件烧录到 ESP32。**选择串口 → 添加固件 → 点击开始**，日常使用无需输入命令，也无需安装开发环境。

适合给开发板写入现成固件、分发工程给其他电脑烧录，以及导入 ESP-IDF 编译输出中的多文件烧录配置。

## 下载

**[下载 Windows 64 位便携版 v1.0.0](https://github.com/soutiuking/esp-flashing-software/raw/refs/heads/main/downloads/ESP32-Flasher-Windows-x64-v1.0.0.zip)** · [SHA-256 校验文件](downloads/ESP32-Flasher-Windows-x64-v1.0.0.zip.sha256) · [更新记录](CHANGELOG.md)

下载 ZIP 后右键选择“全部解压”，再双击 `ESP32烧录工具.exe`。

| 项目 | 要求 |
| --- | --- |
| 操作系统 | Windows 10 / 11，64 位 |
| 开发环境 | 使用便携版无需 Python、ESP-IDF 或 VS Code |
| 网络 | 下载完成后可离线烧录；新电脑所需的串口驱动应提前准备 |
| 硬件连接 | 支持数据传输的 USB 线，以及开发板的下载串口 |
| 固件 | 另行准备与芯片、开发板和模组配置匹配的 bin 文件 |

本仓库的便携包提供烧录工具，**不附带相机工程或其他开发板的固件**。GitHub 的“Code → Download ZIP”下载的是整个源码仓库；只想使用工具，直接点击上面的便携版链接即可。

## 快速开始

### 方式一：烧录单个 bin

1. 连接开发板，打开 `ESP32烧录工具.exe`。
2. 点击“刷新”，在“串口”中选择对应设备，例如 `COM3`。不确定时，可对比拔出和插入开发板前后的串口列表。
3. 点击“添加 bin”，选择固件，在弹窗中填写**固件说明指定的烧录地址**。
4. “芯片”可保持 `auto` 自动识别；Flash 模式、容量和频率通常保持 `keep`。已有明确烧录参数时，按固件说明设置。
5. 点击“开始烧录”，等待显示“烧录成功”。过程中保持 USB 连接，日志会显示连接、写入和数据校验结果。

如果添加后需要调整，选中文件并点击“修改地址”，或双击文件行。点击“移除”可将选中的文件移出烧录列表。

### 方式二：导入 ESP-IDF 烧录配置

如果手里有 ESP-IDF 的完整编译输出，优先采用这种方式：

1. 点击“导入烧录配置”。
2. 选择编译输出目录中的 `flasher_args.json`。
3. 工具会加载配置中的所有 bin、地址、芯片和 Flash 参数，并替换当前文件列表。
4. 确认串口及文件列表后，点击“开始烧录”。

配置文件通常通过相对路径引用 bin，需要一起复制。例如：

```text
firmware/
├── flasher_args.json
├── esp32s3_camera.bin
├── bootloader/
│   └── bootloader.bin
└── partition_table/
    └── partition-table.bin
```

实际目录及文件名以工程生成的配置为准。只复制 `flasher_args.json`，或者移动、重命名它所引用的 bin，会导致找不到文件。

### 方式三：手动添加多个 bin

可以多次点击“添加 bin”，分别为 bootloader、分区表和应用填写各自地址，然后一次烧录。开始前工具会检查文件、地址对齐、容量及写入区域是否重叠。已有 `flasher_args.json` 时，直接导入更方便。

## 烧录地址与文件格式

| 拿到的文件 | 如何使用 |
| --- | --- |
| 单个应用 bin | 应用偏移常见为 `0x10000`；空白芯片通常还需要对应 bootloader 和分区表 |
| 从零地址合并的完整 bin | 起始地址确认是零时，填写 `0x0`；其中已包含所需的引导程序、分区表和应用 |
| 多个分散 bin | 根据该工程的烧录配置，为每个文件分别填写地址 |
| `flasher_args.json` | 使用“导入烧录配置”，自动读取地址和文件 |
| Intel HEX | 当前工具不直接支持，需要取得 bin 或使用支持该芯片及 HEX 的其他烧录工具 |

**添加 bin 时，地址弹窗默认填的是 `0x10000`。烧录从零地址合并的完整固件时，请主动改成 `0x0`。** 文件扩展名和文件名无法可靠判断地址，最终以固件提供者的说明为准；也不要将 HEX 直接改名为 bin。

完整 bin 与其内部对应的分散 bin，应选择其中一种方式加入列表，避免写入区域重叠。完整 bin 会连同中间的填充区一起写入，可能覆盖该范围内的旧设置。

对于 ESP32-S3 相机等项目，N16R8 和 N16R2 的 PSRAM 配置可能不同，需要使用对应模组的固件。自动识别芯片不会自动替你选择正确的 PSRAM 固件版本。

## 复制到另一台电脑使用

将便携 ZIP 和所需固件复制到目标电脑，在目标电脑上解压并打开工具即可。使用单个完整 bin 时，保留该 bin 及其地址说明；使用配置导入时，保留整个固件文件夹的相对目录结构。

目标电脑无需安装编译环境。如果开发板使用 CH340、CP210x 等 USB 转串口芯片，可能需要安装对应厂商驱动；ESP32-S3 原生 USB 串口在 Windows 10 / 11 上通常可自动识别，具体取决于开发板接口和驱动情况。

## 界面参数

| 参数 | 含义与建议 |
| --- | --- |
| 串口 | 选择开发板对应的 COM 口，插拔后点击“刷新” |
| 速度 | 可选 `115200`、`230400`、`460800`、`921600`；默认 `460800`，不稳定时降到 `115200` |
| 芯片 | 默认 `auto` 自动识别，也可手动选择目标芯片 |
| Flash 模式、容量、频率 | 默认 `keep`，保留固件中的相应参数；配置导入时会读取工程设置 |
| 修改地址 | 修改选中的 bin 在 Flash 中的写入位置 |
| 取消 | 中止正在运行的烧录，并释放串口；随后应重新完整烧录 |

界面提供 ESP32、ESP32-S2、ESP32-S3、ESP32-C2、ESP32-C3、ESP32-C6、ESP32-H2 和 ESP32-P4 的芯片选项，底层使用 esptool 4.11.0。各芯片的实际烧录兼容性还需要相应实板验证。

多文件烧录时，进度显示的是**当前文件**，切换文件后可能重新开始。只有全部文件完成写入及校验后，工具才显示成功。完成后会请求开发板重启，若未启动可短按 RESET / EN。

## 常见问题

| 问题 | 处理方法 |
| --- | --- |
| 串口列表为空 | 确认使用 USB 数据线，检查接口及驱动，再点击“刷新”。部分线材只能充电 |
| 提示串口被占用或无法打开 | 关闭串口监视器、其他烧录器等占用串口的软件，重新插拔后选择正确端口 |
| 一直停留在 Connecting | 常见操作是按住 BOOT，短按 RESET / EN，再松开 BOOT；具体下载模式操作以开发板说明为准 |
| 写入中断、报错或不稳定 | 将速度降至 `115200`，换较短的数据线并检查供电 |
| 提示找不到 bin 文件 | 重新选择文件；导入配置时，检查其引用文件的相对路径是否完整保留 |
| 提示地址不正确或区域重叠 | 核对工程地址；工具要求 `0x1000`（4 KB）对齐，并检查相邻文件的擦除扇区 |
| 烧录成功但程序不运行 | 核对芯片、开发板、PSRAM 配置和地址；空白芯片确认已写入 bootloader、分区表及应用，必要时按复位键 |
| 中途取消或断电 | 固件可能不完整，重新烧录；不要将取消状态视为成功 |
| 需要擦除全片或烧录加密固件 | 当前简易工具不提供全片擦除、加密烧录或 eFuse 操作 |

普通烧录仍会擦除并重写所选区域对应的 Flash 扇区。是否能保留旧设置，取决于写入范围、分区表以及新旧固件的兼容性。

## 源码运行与构建

以下内容面向开发者；使用便携版时无需执行这些命令。开发环境采用 Windows 和包含 Tkinter 的 Python 3.11。

### 运行源码

下载源码并进入项目目录，或通过 Git 克隆：

```powershell
git clone https://github.com/soutiuking/esp-flashing-software.git
cd esp-flashing-software
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe esp32_flasher.py
```

### 运行测试

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_flasher
```

测试使用临时文件检查配置导入、文件有效性、地址、容量及重叠，不会向开发板写入固件。

### 构建便携版

在项目目录运行：

```powershell
.\build.ps1
```

脚本会准备项目内的 `.venv`、安装锁定依赖、运行测试、通过 PyInstaller 打包 exe，并生成包含源码和第三方许可的便携 ZIP。首次构建需要网络下载依赖。

已有独立 Python 环境时，可以显式指定路径，例如：

```powershell
.\build.ps1 -PythonExe '.\.venv\Scripts\python.exe'
```

| 输出 | 位置 |
| --- | --- |
| Windows 可执行文件 | `dist/ESP32烧录工具.exe` |
| 便携 ZIP | `downloads/ESP32-Flasher-Windows-x64-v1.0.0.zip` |
| ZIP 的 SHA-256 | `downloads/ESP32-Flasher-Windows-x64-v1.0.0.zip.sha256` |

便携 ZIP 内另有 `SHA256SUMS.txt`，记录包内各文件的 SHA-256。更新可执行程序后，可单独运行 `package_release.py` 重新打包；该脚本会检查实际依赖版本及 exe 内置 esptool 的启动结果。

### GitHub Actions

[Windows 构建流程](https://github.com/soutiuking/esp-flashing-software/actions/workflows/windows.yml) 会在推送到 `main`、提交 Pull Request 或手动触发时运行。成功任务的 Artifacts 中可下载 `ESP32-Flasher-Windows-x64`。Actions 产物和仓库 `downloads/` 中提交的便携包独立保存，构建流程不会自动覆盖仓库文件或发布 GitHub Release。

## 项目结构

| 文件或目录 | 用途 |
| --- | --- |
| `esp32_flasher.py` | 中文界面、串口列表、烧录子进程和进度 |
| `flasher_core.py` | 输入检查、ESP-IDF 配置读取和参数生成 |
| `test_flasher.py` | 配置导入及文件、地址、容量检查测试 |
| `build.ps1` | Windows 构建入口 |
| `package_release.py` | 便携包、源码、许可和校验值打包 |
| `requirements.txt` | 主要依赖及版本 |
| `requirements-lock.txt` | 构建环境的依赖版本清单 |
| `downloads/` | 已提交的 Windows 便携版及校验文件 |
| `.github/workflows/windows.yml` | Windows 自动测试与构建流程 |
| `licenses/` | 打包所用的补充第三方许可文本 |

## 验证状态与反馈

当前已在本机检查界面启动、7 项参数校验测试、ESP-IDF 配置导入，以及打包 exe 的子进程输出和错误退出状态。串口实际写入、自动复位和 USB 驱动兼容性需要连接实物验证。

遇到问题可在 [Issues](https://github.com/soutiuking/esp-flashing-software/issues) 中说明 Windows 版本、开发板及芯片型号、USB 接口方式、烧录速度、所用固件形式，并附上窗口中的相关错误日志。分享日志前请检查是否包含个人文件路径或其他不便公开的信息。

## 许可

本项目按 **GPL-2.0-or-later** 分发，完整文本见 [LICENSE](LICENSE)。底层 esptool 及其他组件版权归各自作者所有，来源与许可说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。便携包附有本项目源码、所用 esptool 源码和第三方许可文件，重新分发时请一并保留。
