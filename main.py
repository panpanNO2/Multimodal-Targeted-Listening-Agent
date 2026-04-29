import os
from agents import PreprocessingAgent, MultimodalParsingAgent, SchedulingAgent

def automated_listening_workflow(video_filename, simulated_transcript):
    print(f"[{'='*15} 启动多模态精听语料 Agent 工作流 {'='*15}]\n")
    
    audio_output = video_filename.replace(".avi", ".mp3").replace(".mkv", ".mp3")
    
    # 阶段 1: 自动化工程预处理 (此处演示流程，实际需本地视频文件)
    preprocessor = PreprocessingAgent()
    # 模拟处理过程
    print(f"[阶段 1] 正在将原始视频 {video_filename} 转换为标准 MP4 并抽取独立音轨 {audio_output}...")
    print(f"[阶段 1] 预处理完成。避免了手动导出 MP4 的繁杂报错。\n")
    
    # 阶段 2: 多模态深层解析
    print("[阶段 2] 调用大模型进行生词与连读/弱读现象的长链推理...")
    parser = MultimodalParsingAgent()
    analysis = parser.analyze_audio_transcript(simulated_transcript)
    print(f"\n【发音与词汇解析报告】\n{analysis}\n")
    
    # 阶段 3: 生成每日 30 分钟复习闭环
    print("[阶段 3] 调度器正在生成每日靶向精听卡片...")
    scheduler = SchedulingAgent()
    plan = scheduler.generate_daily_plan(analysis)
    print(f"\n【30 分钟精听复习计划】\n{plan}\n")
    
    return "工作流闭环执行完毕。"

if __name__ == "__main__":
    # 模拟一份从 Twitch 直播录屏或类似 ZOE.mkv 文件中提取的复杂听力文本
    mock_video_file = "ZOE_live_stream_record.mkv"
    mock_transcript = "And first of all, I want to talk about it. But as a matter of fact, the artificial intelligence infrastructure is far from perfect."
    
    automated_listening_workflow(mock_video_file, mock_transcript)