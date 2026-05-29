<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python版本">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="授權條款">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="平台支援">
</p>

<p align="center">
  <a href="../README.md">English</a> | 
  <a href="README.zh-CN.md">简体中文</a> | 
  <a href="README.zh-TW.md">繁體中文</a>
</p>

<h1 align="center">🐳 DockerTUI</h1>

<p align="center">
  <strong>輕量級、現代化的Docker容器終端管理工具</strong>
</p>

<p align="center">
  <em>使用美觀直觀的TUI介面管理您的Docker容器、映像檔、磁碟區和網路</em>
</p>

---

## 🎉 專案介紹

**DockerTUI** 是一款輕量級、跨平台的Docker容器終端管理工具。基於Python和Textual框架構建，為喜歡在終端工作的開發者和系統管理員提供現代化、響應式的介面。

### 為什麼選擇DockerTUI？

- 🚀 **輕量級**：純Python實現，相依性極少
- 🎨 **現代化UI**：使用Textual框架構建的精美TUI介面
- ⌨️ **鍵盤優先**：為高效使用者設計的快捷鍵操作
- 🖱️ **滑鼠支援**：支援完整的滑鼠互動
- 📊 **即時監控**：CPU、記憶體和網路統計資訊即時更新
- 🌍 **跨平台**：支援Windows、macOS和Linux

### 靈感來源

本專案靈感來自 [lazydocker](https://github.com/jesseduffield/lazydocker)，但旨在更加輕量化，可透過pip輕鬆安裝，無需Go語言或外部相依性。

---

## ✨ 核心特性

### 🐳 容器管理
- **列出所有容器**，帶有狀態指示器（執行中/已停止）
- **啟動、停止、重新啟動、刪除** 容器，一鍵操作
- **即時資源監控**：CPU使用率、記憶體佔用、網路I/O
- **連接埠對應顯示**：一目瞭然查看暴露的連接埠

### 📦 映像檔管理
- **瀏覽所有Docker映像檔**，顯示大小和建立日期
- **刪除未使用的映像檔**，釋放磁碟空間
- **查看映像檔標籤和ID**

### 💾 磁碟區管理
- **列出所有Docker磁碟區**，顯示驅動程式和掛載點
- **刪除不再需要的磁碟區**

### 🌐 網路管理
- **查看所有Docker網路**，顯示驅動程式和子網路資訊
- **刪除自訂網路**

### 📋 日誌檢視器
- **直接在終端查看容器日誌**
- **可設定日誌行數**

### ⌨️ 鍵盤快捷鍵
| 按鍵 | 操作 |
|-----|--------|
| `q` | 結束應用程式 |
| `r` | 重新整理資料 |
| `s` | 啟動選取的容器 |
| `x` | 停止選取的容器 |
| `t` | 重新啟動選取的容器 |
| `d` | 刪除選取的容器 |
| `l` | 查看容器日誌 |
| `i` | 顯示Docker資訊 |
| `1-4` | 切換分頁 |

---

## 🚀 快速開始

### 環境需求

- **Python 3.9+**（建議Python 3.10+）
- **Docker** 已安裝並執行
- Docker常駐程式可存取（Linux/macOS通常透過 `/var/run/docker.sock`）

### 安裝方式

#### 方式一：透過pip安裝（推薦）

```bash
pip install dockertui
```

#### 方式二：從原始碼安裝

```bash
git clone https://github.com/gitstq/DockerTUI.git
cd DockerTUI
pip install -e .
```

### 執行DockerTUI

```bash
dockertui
```

或直接使用Python執行：

```bash
python -m dockertui
```

---

## 📖 詳細使用指南

### 導航操作

DockerTUI採用分頁介面：

1. **容器分頁**（按 `1`）：查看和管理Docker容器
2. **映像檔分頁**（按 `2`）：查看和管理Docker映像檔
3. **磁碟區分頁**（按 `3`）：查看和管理Docker磁碟區
4. **網路分頁**（按 `4`）：查看和管理Docker網路

### 容器操作

1. **選擇容器**：使用方向鍵或滑鼠點擊容器行
2. **啟動**：按 `s` 或點擊「Start」按鈕
3. **停止**：按 `x` 或點擊「Stop」按鈕
4. **重新啟動**：按 `t` 或點擊「Restart」按鈕
5. **刪除**：按 `d` 或點擊「Remove」按鈕（請謹慎操作！）
6. **查看日誌**：按 `l` 或點擊「Logs」按鈕

### 資源監控

對於執行中的容器，DockerTUI顯示：
- **CPU%**：目前CPU使用百分比
- **Memory**：記憶體使用量和百分比
- **Network**：接收(RX)和傳送(TX)位元組數

### Docker資訊

按 `i` 查看Docker系統資訊，包括：
- Docker版本和API版本
- 作業系統和架構
- CPU總數和記憶體
- 容器和映像檔數量

---

## 💡 設計思路

### 為什麼選擇Textual？

我們選擇 [Textual](https://github.com/Textualize/textual) 框架的原因：
- **現代TUI能力**：豐富的元件、響應式版面配置、CSS樣式
- **非同步優先**：完美適配即時更新和監控場景
- **跨平台**：各作業系統行為一致
- **活躍開發**：維護良好，社群不斷壯大

### 專案架構

```
DockerTUI/
├── src/dockertui/
│   ├── __init__.py      # 套件初始化
│   ├── main.py          # 進入點
│   ├── app.py           # 主TUI應用程式
│   ├── widgets.py       # 自訂元件
│   └── docker_client.py # Docker API封裝
├── pyproject.toml       # 專案設定
└── README.md            # 文件
```

### 後續規劃

- [ ] 容器exec shell整合
- [ ] Docker Compose支援
- [ ] 容器統計歷史圖表
- [ ] 多主機Docker支援
- [ ] 自訂主題和配色方案
- [ ] 容器健康檢查顯示
- [ ] 映像檔建置功能

---

## 📦 打包與部署

### 從原始碼建置

```bash
# 複製儲存庫
git clone https://github.com/gitstq/DockerTUI.git
cd DockerTUI

# 建立虛擬環境
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# 或
.venv\Scripts\activate  # Windows

# 安裝開發相依性
pip install -e ".[dev]"

# 執行測試
pytest

# 建置套件
pip install build
python -m build
```

### 建立獨立可執行檔

使用PyInstaller：

```bash
pip install pyinstaller
pyinstaller --onefile --name dockertui src/dockertui/main.py
```

可執行檔將產生在 `dist/dockertui`。

---

## 🤝 貢獻指南

歡迎參與貢獻！以下是開始步驟：

1. **Fork** 本儲存庫
2. **建立** 功能分支 (`git checkout -b feature/amazing-feature`)
3. **提交** 變更 (`git commit -m 'feat: 新增某某功能'`)
4. **推送** 到分支 (`git push origin feature/amazing-feature`)
5. **提交** Pull Request

### 程式碼規範

- 遵循 [PEP 8](https://peps.python.org/pep-0008/) 規範
- 使用 [Black](https://github.com/psf/black) 格式化程式碼
- 使用 [isort](https://pycqa.github.io/isort/) 排序匯入
- 適當加入型別提示

### 提交規範

我們使用 [約定式提交](https://www.conventionalcommits.org/zh-hant/)：
- `feat:` 新功能
- `fix:` 錯誤修復
- `docs:` 文件變更
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 維護任務

---

## 📄 授權條款

本專案採用 **MIT授權條款** 開源 - 詳見 [LICENSE](../LICENSE) 檔案。

---

## 🙏 致謝

- [Textual](https://github.com/Textualize/textual) - 精彩的TUI框架
- [Docker SDK for Python](https://github.com/docker/docker-py) - 官方Docker Python SDK
- [lazydocker](https://github.com/jesseduffield/lazydocker) - 本專案的靈感來源
- [Rich](https://github.com/Textualize/rich) - 美觀的終端格式化函式庫

---

<p align="center">
  DockerTUI團隊 用❤️打造
</p>
