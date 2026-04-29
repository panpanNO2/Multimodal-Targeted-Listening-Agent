# 🎧 Multimodal-Targeted-Listening-Agent

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)]()
[![MoviePy](https://img.shields.io/badge/Media-MoviePy-red)]()
[![LLM](https://img.shields.io/badge/LLM-Gemini_Pro_Multimodal-orange)]()

## 📌 项目背景 (Project Context)
在利用无字幕视频（如 Twitch 直播录像、学术讲座）进行英语精听训练时，学习者常被困于繁琐的物料准备中：视频格式转码报错、难以精准定位复杂的连读 (Linking) 现象以及生词检索耗时。

本系统采用“工程自动化 + 大模型长链推理”的双轨架构，彻底打通从“原始媒体物料”到“结构化学习数据”的闭环。

## ⚙️ 核心逻辑流 (Core Workflow)
1. **Automated Preprocessing**: 接管原始媒体文件，自动化执行视频转码与纯净音轨剥离，扫除格式兼容性障碍。
2. **Multimodal CoT Parsing**: 大模型接收文本/音频流，执行长链推理。不仅仅是转录，而是**极度精准地标注文本中的连读、吞音等发音难点**及超纲词汇。
3. **Daily Routine Scheduling**: 自动将庞杂的解析结果，降维切割为一份严格限时 **30 分钟的每日精听与跟读打卡清单 (Checklist)**。

## 🚀 快速启动 (Quick Start)
```bash
git clone [https://github.com/your-username/Multimodal-Targeted-Listening-Agent.git](https://github.com/your-username/Multimodal-Targeted-Listening-Agent.git)
cd Multimodal-Targeted-Listening-Agent
pip install -r requirements.txt
export GEMINI_API_KEY="your_api_key_here"
python main.py