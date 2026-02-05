# SiliconFlow 语音转文字 API 测试

本项目用于测试 SiliconFlow 的音频转录（语音转文字）API。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 获取 API 密钥

1. 访问 [SiliconFlow](https://siliconflow.cn/)
2. 注册账号并获取 API 密钥

## 配置

### 方式一：环境变量（推荐）

Windows PowerShell:
```powershell
$env:SILICONFLOW_API_KEY="your_api_key_here"
```

Linux/Mac:
```bash
export SILICONFLOW_API_KEY="your_api_key_here"
```

### 方式二：直接在代码中修改

打开 `test_transcription.py` 或 `quick_test.py`，将 `api_key` 替换为你的密钥。

## 使用

### 交互式测试

```bash
python test_transcription.py
```

按照提示输入音频文件路径和选择模型即可。

### 快速测试

```bash
python quick_test.py
```

直接修改代码中的 `audio_file` 路径后运行。

## 支持的模型

- `FunAudioLLM/SenseVoiceSmall` - 推荐中文使用
- `openai/whisper-large-v3` - Whisper大模型
- `distil-whisper/distil-large-v3` - 轻量级Whisper

## 支持的音频格式

- mp3, mp4, mpeg, mpga, m4a, wav, webm

## API 文档

https://docs.siliconflow.cn/cn/api-reference/audio/create-audio-transcriptions
