from flask import Flask, request, jsonify
import base64
import os
from io import BytesIO
from PIL import Image
import face_recognition

app = Flask(__name__)
DATA_DIR = 'face_service_data'
os.makedirs(DATA_DIR, exist_ok=True)

# simple in-memory store: elderId -> face encoding file
encodings = {}

def save_base64_image(b64, filename):
    data = base64.b64decode(b64)
    im = Image.open(BytesIO(data))
    path = os.path.join(DATA_DIR, filename)
    im.save(path)
    return path

@app.route('/register', methods=['POST'])
def register():
    body = request.get_json()
    elderId = body.get('elderId')
    image_b64 = body.get('image_base64')
    if not elderId or not image_b64:
        return jsonify({'error': 'elderId and image_base64 required'}), 400
    path = save_base64_image(image_b64, f'{elderId}.png')
    img = face_recognition.load_image_file(path)
    encs = face_recognition.face_encodings(img)
    if not encs:
        return jsonify({'error': 'no face found'}), 400
    encodings[elderId] = encs[0].tolist()
    return jsonify({'status': 'ok', 'elderId': elderId})

@app.route('/verify', methods=['POST'])
def verify():
    body = request.get_json()
    image_b64 = body.get('image_base64')
    if not image_b64:
        return jsonify({'error': 'image_base64 required'}), 400
    path = save_base64_image(image_b64, 'tmp_verify.png')
    img = face_recognition.load_image_file(path)
    encs = face_recognition.face_encodings(img)
    if not encs:
        return jsonify({'error': 'no face found'}), 400
    target = encs[0]
    for eid, enc in encodings.items():
        matches = face_recognition.compare_faces([enc], target)
        if matches[0]:
            return jsonify({'match': True, 'elderId': eid})
    return jsonify({'match': False}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
