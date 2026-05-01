# PyWebUI Starter

> 一份 Python 代码 + 内置浏览器 = Windows/macOS/Linux 可执行文件。
> 
> **生态与效率的终极整合。** by [@growth-number](https://github.com/growth-number)

## 为什么是这个架构？

| 维度 | PyWebUI | Electron | Qt |
|------|---------|----------|-----|
| 包体大小 | ~30MB | ~150MB | ~50MB |
| 开发速度 | 🚀 周级交付 | 🐢 月级交付 | 🐢 月级交付 |
| UI生态 | Web无限 | Web无限 | 有限 |
| Python集成 | **原生** | 困难 | 困难 |
| 人才获取 | 遍地都是 | 前端+Node | 稀缺 |

## 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/growth-number/py-webui-starter.git
cd py-webui-starter

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行
python main.py
```

## 打包分发

### macOS / Linux
```bash
bash scripts/build.sh
```

### Windows
```cmd
scripts\build.bat
```

打包后的可执行文件在 `dist/` 目录，可直接分发。

## 项目结构

```
.
├── backend/          # Python后端（FastAPI）
│   ├── api.py        # API路由
│   ├── core_logic.py # 业务逻辑（与Web解耦）
│   └── server.py     # 服务器启动
├── frontend/         # Web前端
│   ├── css/style.css
│   ├── js/api-bridge.js  # Python通信封装
│   ├── js/app.js
│   └── index.html
├── scripts/          # 打包脚本
├── main.py           # 应用入口
├── PyWebUI-Starter.spec  # PyInstaller配置
└── requirements.txt
```

## 核心思想

**Python处理逻辑，浏览器负责UI。**

- 后端：任意Python库（Pandas、PyTorch、OpenCV...）
- 前端：任意Web技术（React、Vue、Three.js、ECharts...）
- 通信：HTTP API（本地localhost）
- 打包：PyInstaller单文件可执行程序

## 适用场景

- ✅ 数据可视化工具
- ✅ 配置编辑器 / 启动器
- ✅ 自动化脚本GUI
- ✅ AI应用界面
- ✅ 内部效率工具
- ❌ 3A游戏（请用Unity/Unreal）
- ❌ 系统级软件（请用原生开发）

## License

MIT
