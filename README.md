<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <a href="README.md">English</a> | 
  <a href="READMEs/README.zh-CN.md">简体中文</a> | 
  <a href="READMEs/README.zh-TW.md">繁體中文</a>
</p>

<h1 align="center">🐳 DockerTUI</h1>

<p align="center">
  <strong>A lightweight, modern Terminal User Interface for Docker container management</strong>
</p>

<p align="center">
  <em>Manage your Docker containers, images, volumes, and networks with a beautiful, intuitive TUI</em>
</p>

---

## 🎉 Project Introduction

**DockerTUI** is a lightweight, cross-platform terminal user interface for managing Docker containers. Built with Python and the Textual framework, it provides a modern, responsive interface for developers and system administrators who prefer working in the terminal.

### Why DockerTUI?

- 🚀 **Lightweight**: Pure Python implementation with minimal dependencies
- 🎨 **Modern UI**: Beautiful TUI built with Textual framework
- ⌨️ **Keyboard-First**: Efficient keyboard shortcuts for power users
- 🖱️ **Mouse Support**: Full mouse interaction when available
- 📊 **Real-time Monitoring**: Live CPU, memory, and network stats
- 🌍 **Cross-Platform**: Works on Windows, macOS, and Linux

### Inspiration

This project was inspired by [lazydocker](https://github.com/jesseduffield/lazydocker) but aims to be more lightweight and easier to install via pip, without requiring Go or external dependencies.

---

## ✨ Core Features

### 🐳 Container Management
- **List all containers** with status indicators (running/stopped)
- **Start, stop, restart, and remove** containers with a single keypress
- **Real-time resource monitoring**: CPU usage, memory consumption, network I/O
- **Port mapping display**: See exposed ports at a glance

### 📦 Image Management
- **Browse all Docker images** with size and creation date
- **Remove unused images** to free up disk space
- **View image tags and IDs**

### 💾 Volume Management
- **List all Docker volumes** with driver and mount point
- **Remove volumes** when no longer needed

### 🌐 Network Management
- **View all Docker networks** with driver and subnet info
- **Remove custom networks**

### 📋 Log Viewer
- **View container logs** directly in the terminal
- **Tail logs** with configurable line count

### ⌨️ Keyboard Shortcuts
| Key | Action |
|-----|--------|
| `q` | Quit application |
| `r` | Refresh data |
| `s` | Start selected container |
| `x` | Stop selected container |
| `t` | Restart selected container |
| `d` | Remove selected container |
| `l` | View container logs |
| `i` | Show Docker info |
| `1-4` | Switch between tabs |

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+** (Python 3.10+ recommended)
- **Docker** installed and running
- Docker daemon accessible (usually via `/var/run/docker.sock` on Linux/macOS)

### Installation

#### Option 1: Install via pip (Recommended)

```bash
pip install dockertui
```

#### Option 2: Install from source

```bash
git clone https://github.com/gitstq/DockerTUI.git
cd DockerTUI
pip install -e .
```

### Running DockerTUI

```bash
dockertui
```

Or run directly with Python:

```bash
python -m dockertui
```

---

## 📖 Detailed Usage Guide

### Navigation

DockerTUI uses a tab-based interface:

1. **Containers Tab** (Press `1`): View and manage Docker containers
2. **Images Tab** (Press `2`): View and manage Docker images
3. **Volumes Tab** (Press `3`): View and manage Docker volumes
4. **Networks Tab** (Press `4`): View and manage Docker networks

### Container Operations

1. **Select a container**: Use arrow keys or mouse to click on a container row
2. **Start**: Press `s` or click the "Start" button
3. **Stop**: Press `x` or click the "Stop" button
4. **Restart**: Press `t` or click the "Restart" button
5. **Remove**: Press `d` or click the "Remove" button (use with caution!)
6. **View Logs**: Press `l` or click the "Logs" button

### Resource Monitoring

For running containers, DockerTUI displays:
- **CPU%**: Current CPU usage percentage
- **Memory**: Memory usage with percentage
- **Network**: Bytes received (RX) and transmitted (TX)

### Docker Info

Press `i` to view Docker system information including:
- Docker version and API version
- Operating system and architecture
- Total CPUs and memory
- Container and image counts

---

## 💡 Design Philosophy

### Why Textual?

We chose the [Textual](https://github.com/Textualize/textual) framework because:
- **Modern TUI capabilities**: Rich widgets, responsive layouts, CSS styling
- **Async-first**: Perfect for real-time updates and monitoring
- **Cross-platform**: Consistent behavior across operating systems
- **Active development**: Well-maintained with growing community

### Architecture

```
DockerTUI/
├── src/dockertui/
│   ├── __init__.py      # Package initialization
│   ├── main.py          # Entry point
│   ├── app.py           # Main TUI application
│   ├── widgets.py       # Custom widgets
│   └── docker_client.py # Docker API wrapper
├── pyproject.toml       # Project configuration
└── README.md            # Documentation
```

### Future Plans

- [ ] Container exec shell integration
- [ ] Docker Compose support
- [ ] Container stats history graphs
- [ ] Multi-host Docker support
- [ ] Custom themes and color schemes
- [ ] Container health check display
- [ ] Image build functionality

---

## 📦 Packaging & Deployment

### Building from Source

```bash
# Clone the repository
git clone https://github.com/gitstq/DockerTUI.git
cd DockerTUI

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate  # Windows

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Build package
pip install build
python -m build
```

### Creating a Standalone Executable

Using PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile --name dockertui src/dockertui/main.py
```

The executable will be in `dist/dockertui`.

---

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'feat: add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Code Style

- Follow [PEP 8](https://peps.python.org/pep-0008/) guidelines
- Use [Black](https://github.com/psf/black) for formatting
- Use [isort](https://pycqa.github.io/isort/) for import sorting
- Add type hints where appropriate

### Commit Convention

We use [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Maintenance tasks

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Textual](https://github.com/Textualize/textual) - Amazing TUI framework
- [Docker SDK for Python](https://github.com/docker/docker-py) - Official Docker Python SDK
- [lazydocker](https://github.com/jesseduffield/lazydocker) - Inspiration for this project
- [Rich](https://github.com/Textualize/rich) - Beautiful terminal formatting

---

<p align="center">
  Made with ❤️ by the DockerTUI Team
</p>
