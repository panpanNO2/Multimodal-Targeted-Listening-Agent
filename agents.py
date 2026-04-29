import os
import google.generativeai as genai
from moviepy.editor import VideoFileClip

# 初始化 Gemini API (请在运行环境中配置 GEMINI_API_KEY)
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-pro')

class PreprocessingAgent:
    """工程预处理 Agent：负责视频转码与音频无损提取"""
    def process_media(self, input_video_path, output_audio_path):
        print(f"[PreprocessingAgent] 正在接管媒体文件: {input_video_path}")
        try:
            # 自动转码并提取纯净音轨 (解决导出报错或格式不兼容痛点)
            video = VideoFileClip(input_video_path)
            video.audio.write_audiofile(output_audio_path, logger=None)
            print(f"[PreprocessingAgent] 音轨提取成功: {output_audio_path}")
            return True
        except Exception as e:
            print(f"[PreprocessingAgent] 媒体处理失败: {e}")
            return False

class MultimodalParsingAgent:
    """多模态解析 Agent：执行长文本听写与发音难点长链推理"""
    def analyze_audio_transcript(self, transcript_text):
        prompt = f"""
        你是一个顶级的英语听力与语音学解析专家。请对以下听力文本进行长链推理分析：
        1. 识别并高亮标注文本中的【超纲生词】及其语境释义。
        2. 极度精确地定位文本中的【连读 (Linking)】、【吞音 (Elision)】和【弱读 (Reduction)】现象，并用音标解释发音规则。
        3. 给出跟读训练的重点提示。
        
        听力文本：{transcript_text}
        """
        response = model.generate_content(prompt)
        return response.text

class SchedulingAgent:
    """闭环调度 Agent：生成每日靶向复习卡片"""
    def generate_daily_plan(self, analysis_result):
        prompt = f"""
        基于以下听力解析结果，为用户动态生成一份【30分钟每日靶向精听与跟读复习计划】。
        要求：
        1. 任务必须精确拆分为 30 分钟的时间块（例如：5分钟生词扫盲，15分钟连读节点盲听，10分钟影子跟读）。
        2. 以 Markdown 待办列表 (Checklist) 的形式输出，必须具有极强的可执行性。
        
        解析结果：\n{analysis_result}
        """
        response = model.generate_content(prompt)
        return response.text