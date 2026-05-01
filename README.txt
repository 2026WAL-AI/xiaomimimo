# Multi-Agent AI System

## 启动方式

1. 安装依赖
pip install -r requirements.txt

2. 设置API KEY
export OPENAI_API_KEY=你的key

3. 启动后端
cd backend
uvicorn main:app --reload

4. 打开前端
直接打开 frontend/index.html

---

## 功能

- 多Agent协同（规划/知识/代码/调试/报告）
- 自动生成代码
- 自动生成项目报告
- SQLite数据存储

---

## 打包zip

在项目根目录执行：

Windows:
powershell Compress-Archive -Path multi-agent-system -DestinationPath project.zip

Linux/Mac:
zip -r project.zip multi-agent-system