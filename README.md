# 🎵 语音性格分析

用AI分析你的声音特质，了解自己的声音是磁性、温柔、活泼还是成熟。

## 功能

- 🎤 录音分析
- 📊 性格特质柱状图
- 📁 支持上传音频文件
- 🌐 跨平台（Mac/Windows/手机）

## 使用方法

### 1. 克隆项目

```bash
git clone https://github.com/你的用户名/voice-personality-analyzer.git
cd voice-personality-analyzer
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行

```bash
python3 web_voice_analyzer.py
```

### 4. 打开网页

浏览器访问：http://localhost:5001

## 操作步骤

1. 点击🎤按钮开始录音
2. 依次朗读4段话：
   - "很高兴认识你"
   - "我喜欢你"
   - "我们去玩吧！"
   - "我有很重要的事"
3. 查看分析结果

## 技术栈

- **后端**：Python + Flask + Librosa
- **前端**：HTML + CSS + JavaScript
- **音频分析**：Librosa（音高、音色、语速、能量）

## License

MIT
