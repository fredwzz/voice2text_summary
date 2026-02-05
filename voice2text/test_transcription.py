"""
SiliconFlow 语音转文字 API 测试脚本
"""
import os
import sys
import io
import requests
from pathlib import Path

# 设置控制台输出为 UTF-8，解决 Windows 中文乱码问题
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


class SiliconFlowTranscription:
    def __init__(self, api_key: str):
        """初始化API客户端

        Args:
            api_key: SiliconFlow API密钥
        """
        self.api_key = api_key
        self.base_url = "https://api.siliconflow.cn/v1"
        self.headers = {
            "Authorization": f"Bearer {api_key}"
        }

    def transcribe(
        self,
        audio_file: str | Path,
        model: str = "FunAudioLLM/SenseVoiceSmall",
        language: str = "auto",
        response_format: str = "json"
    ) -> dict:
        """调用语音转文字API

        Args:
            audio_file: 音频文件路径
            model: 模型名称
            language: 语言代码，auto表示自动检测
            response_format: 响应格式，json或text

        Returns:
            API响应结果
        """
        url = f"{self.base_url}/audio/transcriptions"

        # 确保文件存在
        audio_path = Path(audio_file)
        if not audio_path.exists():
            raise FileNotFoundError(f"音频文件不存在: {audio_file}")

        # 准备请求数据
        files = {
            "file": (audio_path.name, open(audio_path, "rb"), audio_path.suffix[1:])
        }
        data = {
            "model": model,
            "language": language,
            "response_format": response_format
        }

        try:
            response = requests.post(
                url,
                headers=self.headers,
                files=files,
                data=data,
                timeout=60
            )
            response.raise_for_status()
            return response.json()
        finally:
            files["file"][1].close()


def main():
    """主测试函数"""
    # 从环境变量获取API密钥，如果没有则使用默认值
    api_key = os.environ.get("SILICONFLOW_API_KEY", "sk-ztphvubueebgpzlzyvjavciqbpyiqdtdikxnbjgquwpxllck")

    # 创建客户端
    client = SiliconFlowTranscription(api_key)

    # 指定音频文件路径
    audio_file = input("请输入音频文件路径: ").strip() or "sample.mp3"

    # 模型选项
    model_options = {
        "1": "TeleAI/TeleSpeechASR",
        "2": "openai/whisper-large-v3",
        "3": "distil-whisper/distil-large-v3"
    }

    print("\n可用模型:")
    for key, model in model_options.items():
        print(f"  {key}. {model}")

    model_choice = input("\n选择模型 (默认1): ").strip() or "1"
    model = model_options.get(model_choice, model_options["1"])

    # 语言选项
    language = input("输入语言代码 (auto为自动检测，默认auto): ").strip() or "auto"

    print(f"\n开始转录...")
    print(f"  文件: {audio_file}")
    print(f"  模型: {model}")
    print(f"  语言: {language}")

    try:
        result = client.transcribe(audio_file, model=model, language=language)

        print("\n" + "="*50)
        print("转录结果:")
        print("="*50)
        print(result.get("text", "未获取到文本"))
        print("="*50)

        # 打印完整响应（调试用）
        print("\n完整响应:")
        print(result)

    except FileNotFoundError as e:
        print(f"\n错误: {e}")
    except requests.exceptions.HTTPError as e:
        print(f"\nHTTP错误: {e}")
        print(f"响应内容: {e.response.text}")
    except Exception as e:
        print(f"\n发生错误: {e}")


if __name__ == "__main__":
    main()
