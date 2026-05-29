<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python版本">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="许可证">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="平台支持">
</p>

<p align="center">
  <a href="../README.md">English</a> | 
  <a href="README.zh-CN.md">简体中文</a> | 
  <a href="README.zh-TW.md">繁體中文</a>
</p>

<h1 align="center">🐳 DockerTUI</h1>

<p align="center">
  <strong>轻量级、现代化的Docker容器终端管理工具</strong>
</p>

<p align="center">
  <em>使用美观直观的TUI界面管理您的Docker容器、镜像、卷和网络</em>
</p>

---

## 🎉 项目介绍

**DockerTUI** 是一款轻量级、跨平台的Docker容器终端管理工具。基于Python和Textual框架构建，为喜欢在终端工作的开发者和系统管理员提供现代化、响应式的界面。

### 为什么选择DockerTUI？

- 🚀 **轻量级**：纯Python实现，依赖极少
- 🎨 **现代化UI**：使用Textual框架构建的精美TUI界面
- ⌨️ **键盘优先**：为高效用户设计的快捷键操作
- 🖱️ **鼠标支持**：支持完整的鼠标交互
- 📊 **实时监控**：CPU、内存和网络统计信息实时更新
- 🌍 **跨平台**：支持Windows、macOS和Linux

### 灵感来源

本项目灵感来自 [lazydocker](https://github.com/jesseduffield/lazydocker)，但旨在更加轻量化，可通过pip轻松安装，无需Go语言或外部依赖。

---

## ✨ 核心特性

### 🐳 容器管理
- **列出所有容器**，带有状态指示器（运行中/已停止）
- **启动、停止、重启、删除** 容器，一键操作
- **实时资源监控**：CPU使用率、内存占用、网络I/O
- **端口映射显示**：一目了然查看暴露的端口

### 📦 镜像管理
- **浏览所有Docker镜像**，显示大小和创建日期
- **删除未使用的镜像**，释放磁盘空间
- **查看镜像标签和ID**

### 💾 卷管理
- **列出所有Docker卷**，显示驱动和挂载点
- **删除不再需要的卷**

### 🌐 网络管理
- **查看所有Docker网络**，显示驱动和子网信息
- **删除自定义网络**

### 📋 日志查看器
- **直接在终端查看容器日志**
- **可配置日志行数**

### ⌨️ 键盘快捷键
| 按键 | 操作 |
|-----|--------|
| `q` | 退出应用 |
| `r` | 刷新数据 |
| `s` | 启动选中的容器 |
| `x` | 停止选中的容器 |
| `t` | 重启选中的容器 |
| `d` | 删除选中的容器 |
| `l` | 查看容器日志 |
| `i` | 显示Docker信息 |
| `1-4` | 切换标签页 |

---

## 🚀 快速开始

### 环境要求

- **Python 3.9+**（推荐Python 3.10+）
- **Docker** 已安装并运行
- Docker守护进程可访问（Linux/macOS通常通过 `/var/run/docker.sock`）

### 安装方式

#### 方式一：通过pip安装（推荐）

```bash
pip install dockertui
```

#### 方式二：从源码安装

```bash
git clone https://github.com/gitstq/DockerTUI.git
cd DockerTUI
pip install -e .
```

### 运行DockerTUI

```bash
dockertui
```

或直接使用Python运行：

```bash
python -m dockertui
```

---

## 📖 详细使用指南

### 导航操作

DockerTUI采用标签页界面：

1. **容器标签页**（按 `1`）：查看和管理Docker容器
2. **镜像标签页**（按 `2`）：查看和管理Docker镜像
3. **卷标签页**（按 `3`）：查看和管理Docker卷
4. **网络标签页**（按 `4`）：查看和管理Docker网络

### 容器操作

1. **选择容器**：使用方向键或鼠标点击容器行
2. **启动**：按 `s` 或点击"Start"按钮
3. **停止**：按 `x` 或点击"Stop"按钮
4. **重启**：按 `t` 或点击"Restart"按钮
5. **删除**：按 `d` 或点击"Remove"按钮（请谨慎操作！）
6. **查看日志**：按 `l` 或点击"Logs"按钮

### 资源监控

对于运行中的容器，DockerTUI显示：
- **CPU%**：当前CPU使用百分比
- **Memory**：内存使用量和百分比
- **Network**：接收(RX)和发送(TX)字节数

### Docker信息

按 `i` 查看Docker系统信息，包括：
- Docker版本和API版本
- 操作系统和架构
- CPU总数和内存
- 容器和镜像数量

---

## 💡 设计思路

### 为什么选择Textual？

我们选择 [Textual](https://github.com/Textualize/textual) 框架的原因：
- **现代TUI能力**：丰富的组件、响应式布局、CSS样式
- **异步优先**：完美适配实时更新和监控场景
- **跨平台**：各操作系统行为一致
- **活跃开发**：维护良好，社区不断壮大

### 项目架构

```
DockerTUI/
├── src/dockertui/
│   ├── __init__.py      # 包初始化
│   ├── main.py          # 入口点
│   ├── app.py           # 主TUI应用
│   ├── widgets.py       # 自定义组件
│   └── docker_client.py # Docker API封装
├── pyproject.toml       # 项目配置
└── README.md            # 文档
```

### 后续规划

- [ ] 容器exec shell集成
- [ ] Docker Compose支持
- [ ] 容器统计历史图表
- [ ] 多主机Docker支持
- [ ] 自定义主题和配色方案
- [ ] 容器健康检查显示
- [ ] 镜像构建功能

---

## 📦 打包与部署

### 从源码构建

```bash
# 克隆仓库
git clone https://github.com/gitstq/DockerTUI.git
cd DockerTUI

# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# 或
.venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 构建包
pip install build
python -m build
```

### 创建独立可执行文件

使用PyInstaller：

```bash
pip install pyinstaller
pyinstaller --onefile --name dockertui src/dockertui/main.py
```

可执行文件将生成在 `dist/dockertui`。

---

## 🤝 贡献指南

欢迎参与贡献！以下是开始步骤：

1. **Fork** 本仓库
2. **创建** 功能分支 (`git checkout -b feature/amazing-feature`)
3. **提交** 更改 (`git commit -m 'feat: 添加某某功能'`)
4. **推送** 到分支 (`git push origin feature/amazing-feature`)
5. **提交** Pull Request

### 代码规范

- 遵循 [PEP 8](https://peps.python.org/pep-0008/) 规范
- 使用 [Black](https://github.com/psf/black) 格式化代码
- 使用 [isort](https://pycqa.github.io/isort/) 排序导入
- 适当添加类型提示

### 提交规范

我们使用 [约定式提交](https://www.conventionalcommits.org/zh-hans/)：
- `feat:` 新功能
- `fix:` 错误修复
- `docs:` 文档更改
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 维护任务

---

## 📄 开源协议

本项目采用 **MIT协议** 开源 - 详见 [LICENSE](../LICENSE) 文件。

---

## 🙏 致谢

- [Textual](https://github.com/Textualize/textual) - 精彩的TUI框架
- [Docker SDK for Python](https://github.com/docker/docker-py) - 官方Docker Python SDK
- [lazydocker](https://github.com/jesseduffield/lazydocker) - 本项目的灵感来源
- [Rich](https://github.com/Textualize/rich) - 美观的终端格式化库

---

<p align="center">
  DockerTUI团队 用❤️打造
</p>
