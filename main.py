#!/usr/bin/env python3
"""
PyWebUI Starter
by growth-number
一份 Python 代码 + 内置浏览器 = 多平台可执行文件
"""
import sys
import os
import threading
import webbrowser
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from backend.server import run_server


def open_browser(url, delay=1.5):
    """延迟后打开系统浏览器"""
    time.sleep(delay)
    webbrowser.open(url)


def main():
    # 启动后端服务
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    url = "http://127.0.0.1:8000"

    # 尝试使用 pywebview 桌面窗口（把 import 也包进来）
    try:
        import webview
        webview.create_window(
            title="PyWebUI Starter - JSON工具",
            url=url,
            width=1280,
            height=800,
            min_size=(800, 600),
            text_select=True
        )
        print(f"🚀 启动桌面窗口: {url}")
        webview.start(debug=False)
    except Exception as e:
        # 无 GUI 后端时回退到系统浏览器
        print(f"⚠️  无法启动桌面窗口: {e}")
        print(f"🌐 回退到系统浏览器: {url}")

        browser_thread = threading.Thread(target=open_browser, args=(url,))
        browser_thread.daemon = True
        browser_thread.start()

        print(f"📡 服务运行中，按 Ctrl+C 停止")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 已停止")


if __name__ == "__main__":
    main()

