from flask import Flask, request, jsonify
from flask_cors import CORS
import datetime
import os

app = Flask(__name__)

# 基础配置
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024  # 单次请求最大 64KB

ALLOWED_ORIGINS = [origin.strip() for origin in os.getenv("ALLOWED_ORIGINS", "*").split(",") if origin.strip()]
API_TOKEN = os.getenv("NOTES_API_TOKEN", "").strip()

if ALLOWED_ORIGINS == ["*"]:
    CORS(app)
else:
    CORS(app, resources={r"/save": {"origins": ALLOWED_ORIGINS}})

# 修改为 F 盘路径
SAVE_DIR = "F:/MyNotes"
SAVE_FILE = os.path.join(SAVE_DIR, "notes.txt")

# 自动创建文件夹逻辑
def ensure_save_dir() -> bool:
    if os.path.exists(SAVE_DIR):
        return True

    try:
        os.makedirs(SAVE_DIR)
        print(f"文件夹已创建: {SAVE_DIR}")
        return True
    except Exception as e:
        print(f"创建文件夹失败，请检查 F 盘是否存在: {e}")
        return False


ensure_save_dir()


@app.route('/health', methods=['GET'])
def health_check():
    dir_ok = ensure_save_dir()
    return jsonify({
        "status": "ok",
        "time": datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "save_dir": SAVE_DIR,
        "save_dir_available": dir_ok
    }), 200

@app.route('/save', methods=['POST'])
def save_text():
    if API_TOKEN:
        token = request.headers.get("X-API-Token", "").strip()
        if token != API_TOKEN:
            return jsonify({"status": "error", "message": "unauthorized"}), 401

    if not request.is_json:
        return jsonify({"status": "error", "message": "请求必须是 JSON"}), 400

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"status": "error", "message": "无效 JSON"}), 400

    content = str(data.get('text', '')).strip()
    url = str(data.get('url', '未知链接')).strip()

    if not content:
        return jsonify({"status": "error", "message": "text 不能为空"}), 400

    if len(content) > 10000:
        return jsonify({"status": "error", "message": "text 过长，最多 10000 字符"}), 400

    if not ensure_save_dir():
        return jsonify({"status": "error", "message": "保存目录不可用"}), 500

    try:
        # 使用 'a' 模式表示追加写入
        with open(SAVE_FILE, "a", encoding="utf-8") as f:
            f.write(f"时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"来源: {url or '未知链接'}\n")
            f.write(f"内容: {content}\n")
            f.write("-" * 30 + "\n")
    except OSError as e:
        return jsonify({"status": "error", "message": f"写入失败: {e}"}), 500

    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    print("服务已启动，正在等待浏览器发送句子...")
    app.run(port=5000)