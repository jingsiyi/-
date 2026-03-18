import os
import random
import tkinter as tk
from tkinter import messagebox

# 配置路径（与后端保持一致）
SAVE_FILE = "F:/MyNotes/notes.txt"

def show_review():
    if not os.path.exists(SAVE_FILE):
        return

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            content = f.read()
            
        # 根据你后端的分割线 "-" * 30 拆分句子
        blocks = [b.strip() for b in content.split("-" * 30) if b.strip()]
        
        if not blocks:
            return

        # 随机抽取一条
        selected_note = random.choice(blocks)

        # 弹窗显示
        root = tk.Tk()
        root.withdraw()  # 隐藏主窗口
        root.attributes("-topmost", True)  # 确保弹窗在最前面
        
        messagebox.showinfo("📖 划词复习提醒", selected_note)
        
        root.destroy()
    except Exception as e:
        print(f"读取复习内容出错: {e}")

if __name__ == "__main__":
    show_review()