@echo off
chcp 65001 >nul
title EduAgent 一键启动
cd /d "%~dp0"

echo ==========================================
echo    EduAgent 教育 AI 平台一键启动脚本
echo ==========================================
echo.

:: 检查 .env 配置文件
if not exist "backend\.env" (
    echo [警告] 后端配置文件 backend\.env 不存在
    if exist "backend\.env.example" (
        echo 正在从 .env.example 创建 .env...
        copy "backend\.env.example" "backend\.env" >nul
        echo.
        echo [提示] 已自动创建 backend\.env，请编辑该文件填入您的 API Key，
        echo        然后重新运行此脚本。
    ) else (
        echo [提示] 请手动创建 backend\.env 并配置 API Key
    )
    pause
    exit /b 1
)

:: 检查 uv
where uv >nul 2>nul
if %errorlevel% neq 0 (
    echo [错误] 未找到 uv，请先安装 uv
    echo   安装指南：https://docs.astral.sh/uv/getting-started/installation/
    pause
    exit /b 1
)

:: 检查 pnpm
where pnpm >nul 2>nul
if %errorlevel% neq 0 (
    echo [错误] 未找到 pnpm，请先安装 pnpm
    echo   安装指南：https://pnpm.io/installation
    pause
    exit /b 1
)

:: 同步后端依赖（包含本地 editable 的 kimi-cli）
echo [1/4] 正在同步后端依赖 (uv sync) ...
cd /d "%~dp0backend"
uv sync
if %errorlevel% neq 0 (
    echo [错误] 后端依赖同步失败，请检查 pyproject.toml 和网络连接
    pause
    exit /b 1
)

:: 同步前端依赖
echo [2/4] 正在同步前端依赖 (pnpm install) ...
cd /d "%~dp0frontend"
call pnpm install
if %errorlevel% neq 0 (
    echo [错误] 前端依赖安装失败，请检查 package.json 和网络连接
    pause
    exit /b 1
)

:: 启动后端
echo [3/4] 正在启动后端服务 (FastAPI) ...
start "EduAgent - 后端 (端口 8000)" cmd /k "cd /d "%~dp0backend" && .venv\Scripts\python.exe main.py"

:: 等待后端初始化
timeout /t 3 /nobreak >nul

:: 启动前端
echo [4/4] 正在启动前端服务 (Next.js) ...
start "EduAgent - 前端 (端口 3000)" cmd /k "cd /d "%~dp0frontend" && pnpm dev"

:: 等待前端服务就绪（Next.js 首次启动通常需要 6-10 秒）
echo 正在等待前端服务就绪，请稍候...
timeout /t 8 /nobreak >nul

:: 打开默认浏览器
echo 正在打开浏览器...
start http://localhost:3000

echo.
echo ==========================================
echo  服务已启动，浏览器即将打开
echo ==========================================
echo.
echo  前端地址: http://localhost:3000
echo  后端地址: http://localhost:8000
echo.
echo  关闭服务请直接关闭对应的窗口
echo.

pause
