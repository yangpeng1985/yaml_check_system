# YAML 配置检查系统使用指南

## 进入目录

```bash
cd /path/to/yaml_check_system
```
## 创建并激活虚拟环境

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境 (macOS / Linux)
source venv/bin/activate

# 激活虚拟环境 (Windows)
venv\Scripts\activate
```

## 安装依赖包

```bash
pip install -r requirements.txt
```

## 运行Flask程序

```bash
# 使用 Flask CLI
flask run

# 或直接运行入口脚本
python app.py
```

## 在浏览器访问系统

http://127.0.0.1:5000
