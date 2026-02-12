# web_voice_analyzer.py
from flask import Flask, render_template, request, jsonify
import os
import wave
import numpy as np
import librosa

app = Flask(__name__)

class VoiceAnalyzer:
    def __init__(self):
        self.sample_rate = 16000
        
    def analyze_audio(self, audio_path):
        """分析音频"""
        try:
            y, sr = librosa.load(audio_path, sr=self.sample_rate)
            
            # 1. 音高
            f0, _, _ = librosa.pyin(y, fmin=50, fmax=500, sr=sr)
            f0_clean = f0[np.isfinite(f0)]
            pitch_mean = float(np.mean(f0_clean)) if len(f0_clean) > 0 else 150
            
            # 2. 音色
            centroid = float(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)))
            flatness = float(np.mean(librosa.feature.spectral_flatness(y=y)))
            
            # 3. 语速
            duration = len(y) / sr
            rms = librosa.feature.rms(y=y)[0]
            energy_changes = np.sum(np.diff(rms / (np.max(rms) + 1e-10)) > 0.3)
            speaking_rate = energy_changes / duration * 60 if duration > 0 else 3
            
            # 4. 能量
            energy = float(np.mean(rms))
            
            # 分析性格
            result = self.analyze_personality(pitch_mean, centroid, speaking_rate, energy)
            desc = self.describe(result)
            
            return {
                'success': True,
                'features': {
                    'pitch': pitch_mean,
                    'centroid': centroid,
                    'speaking_rate': speaking_rate,
                    'energy': energy
                },
                'personality': result,
                'description': desc
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def analyze_personality(self, pitch, centroid, speaking_rate, energy):
        """分析性格"""
        result = {}
        
        # 磁性
        result['magnetism'] = min(100, max(0, (
            (200 - pitch) * 0.3 +
            centroid * 0.02 +
            energy * 500
        )))
        
        # 温柔
        result['gentleness'] = min(100, max(0, (
            (6 - speaking_rate) * 15 +
            (250 - abs(pitch - 200)) * 0.2
        )))
        
        # 活泼
        result['liveliness'] = min(100, max(0, (
            speaking_rate * 15 +
            energy * 400
        )))
        
        # 成熟
        result['maturity'] = min(100, max(0, (
            (200 - pitch) * 0.5 +
            50
        )))
        
        return result
    
    def describe(self, result):
        """生成描述"""
        desc = []
        
        if result['magnetism'] > 65:
            desc.append("声音磁性有质感")
        elif result['magnetism'] > 40:
            desc.append("声音比较清亮")
        else:
            desc.append("声音轻柔细腻")
            
        if result['gentleness'] > 60:
            desc.append("说话温柔让人安心")
            
        if result['liveliness'] > 60:
            desc.append("语调活泼有活力")
        elif result['liveliness'] < 40:
            desc.append("说话沉稳不急躁")
            
        return desc

analyzer = VoiceAnalyzer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'audio' not in request.files:
        return jsonify({'success': False, 'error': '没有音频文件'})
    
    # 保存临时文件
    audio_file = request.files['audio']
    temp_path = 'temp_audio.wav'
    audio_file.save(temp_path)
    
    # 分析
    result = analyzer.analyze_audio(temp_path)
    
    # 删除临时文件
    os.remove(temp_path)
    
    return jsonify(result)

if __name__ == '__main__':
    os.makedirs('templates', exist_ok=True)
    print("🚀 启动语音分析网页...")
    print("📱 请在浏览器打开: http://localhost:5001")
    app.run(host='0.0.0.0', port=5001, debug=True)
