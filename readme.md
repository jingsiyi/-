# Simple Web Quote Saver (Web-to-Local)

这是一个简单的划词保存工具，可以将浏览器中选中的文字保存到本地 F 盘，并在开机时进行随机复习。

## 🚀 功能特性
- **划词保存**：在网页选中文字，按下快捷键即可保存。
- **本地存储**：数据存储在本地 `F:/MyNotes/notes.txt`，隐私可控。
- **开机提醒**：通过 Python 脚本实现开机自动弹窗复习。
- **轻量后端**：基于 Flask 构建的高性能本地 API。

## 🛠️ 安装与使用

### 1. 后端准备 (Python)
确保安装了必要依赖：
```bash
pip install flask flask-cors