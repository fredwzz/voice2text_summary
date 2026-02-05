"""
SiliconFlow 语音转文字快速测试脚本
直接修改下面的配置后运行
"""
import requests

# ============ 配置区域 ============
API_KEY = "sk-ztphvubueebgpzlzyvjavciqbpyiqdtdikxnbjgquwpxllck"  # 替换为你的API密钥
AUDIO_FILE = r"C:\ai_test\voice2text\test_case\audio.wav"      # 替换为你的音频文件路径
MODEL = "TeleAI/TeleSpeechASR"  # 模型选择
# ===================================


def transcribe_audio(api_key: str, audio_file: str, model: str) -> str:
    """调用语音转文字API"""
    url = "https://api.siliconflow.cn/v1/audio/transcriptions"

    headers = {"Authorization": f"Bearer {api_key}"}

    with open(audio_file, "rb") as f:
        files = {"file": (audio_file, f, "audio/mpeg")}
        data = {"model": model, "language": "auto"}

        response = requests.post(url, headers=headers, files=files, data=data)
        response.raise_for_status()
        return response.json()["text"]


if __name__ == "__main__":
    from pathlib import Path

    try:
        print(f"正在处理文件: {AUDIO_FILE}")
        text = transcribe_audio(API_KEY, AUDIO_FILE, MODEL)
        print("\n转录结果:")
        print("=" * 50)
        print(text)
        print("=" * 50)

        # 保存到文件
        output_file = Path(AUDIO_FILE).stem + "_transcript.txt"
        output_path = Path(AUDIO_FILE).parent / output_file

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"\n转录结果已保存到: {output_path}")

    except FileNotFoundError:
        print(f"错误: 找不到文件 {AUDIO_FILE}")
    except requests.exceptions.HTTPError as e:
        print(f"API错误: {e}")
        print(f"响应: {e.response.text}")
    except Exception as e:
        print(f"错误: {e}")
