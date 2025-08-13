import streamlit as st
import json
import os
from datetime import datetime

# 确保数据文件存在
DATA_FILE = "chat_data.json"
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([], f)

# 页面配置
st.set_page_config(
    page_title="简易聊天室",
    page_icon="💬",
    layout="wide"
)

# 标题
st.title("💬 简易聊天室")
st.write("无需登录，直接留言聊天吧！")
st.write("Powered by WYH")

# 加载消息
def load_messages():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# 保存消息
def save_message(username, message):
    messages = load_messages()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    messages.append({
        "username": username,
        "message": message,
        "timestamp": timestamp
    })
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

# 显示消息
def display_messages():
    messages = load_messages()
    for msg in messages:
        with st.chat_message("user"):
            st.write(f"**{msg['username']}** ({msg['timestamp']}): {msg['message']}")

# 聊天输入
display_messages()

username = st.text_input("你的昵称", key="username")
message = st.chat_input("输入你的消息...", key="message")

if message and username:
    save_message(username, message)

    st.rerun()
