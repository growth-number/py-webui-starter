#!/bin/bash
set -e
echo "📦 安装 PyInstaller..."
pip install pyinstaller
echo "🔨 开始打包..."
pyinstaller PyWebUI-Starter.spec
echo "✅ 完成！可执行文件位于 dist/ 目录"
