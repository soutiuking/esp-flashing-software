param([string]$PythonExe = '')
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not $PythonExe) {
    $PythonExe = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
    if (-not (Test-Path -LiteralPath $PythonExe)) {
        python -m venv (Join-Path $PSScriptRoot '.venv')
        if ($LASTEXITCODE -ne 0) { throw '创建 Python 环境失败' }
    }
}
& $PythonExe -m pip install -r requirements-lock.txt
if ($LASTEXITCODE -ne 0) { throw '安装依赖失败' }
& $PythonExe -m unittest -v test_flasher
if ($LASTEXITCODE -ne 0) { throw '测试失败' }
& $PythonExe -m PyInstaller --noconfirm --clean --onefile --windowed --name 'ESP32烧录工具' --collect-all esptool --distpath dist --workpath build esp32_flasher.py
if ($LASTEXITCODE -ne 0) { throw '打包失败' }
& $PythonExe package_release.py
if ($LASTEXITCODE -ne 0) { throw '生成便携包失败' }
