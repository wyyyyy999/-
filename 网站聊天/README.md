# 简易聊天室部署指南

这个项目是一个基于Python和Streamlit的简易聊天室应用，用户无需登录即可留言聊天。

## 本地运行
1. 安装依赖
   ```
   pip install -r requirements.txt
   ```
2. 运行应用
   ```
   streamlit run app.py
   ```

## 部署到Streamlit Community Cloud
1. 将代码上传到GitHub仓库
2. 访问 [Streamlit Community Cloud](https://share.streamlit.io/)
3. 使用GitHub账号登录
4. 点击 "New app" 按钮
5. 选择你的仓库、分支和主文件 (app.py)
6. 点击 "Deploy!" 按钮

## 文件说明
- `app.py`: 应用主文件
- `requirements.txt`: 依赖包列表
- `chat_data.json`: 存储聊天记录的文件