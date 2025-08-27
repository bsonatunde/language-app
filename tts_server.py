from flask import Flask, request, send_file, jsonify
from TTS.api import TTS
import tempfile
import os

app = Flask(__name__)

tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False, gpu=False)

@app.route('/tts', methods=['POST'])
def tts_endpoint():
    data = request.get_json()
    text = data.get('text', '')
    lang = data.get('lang', 'en')  # Coqui TTS model is English by default
    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as fp:
        tts.tts_to_file(text=text, file_path=fp.name)
        fp.close()
        with open(fp.name, 'rb') as audio_file:
            audio_bytes = audio_file.read()
        os.unlink(fp.name)
    # Return audio as base64
    import base64
    audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')
    return jsonify({'audioContent': audio_base64})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
