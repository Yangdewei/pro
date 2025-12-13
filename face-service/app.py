from flask import Flask, request, jsonify
import base64
import os
from io import BytesIO
from PIL import Image
import face_recognition
import json

app = Flask(__name__)
DATA_DIR = 'face_service_data'
ENC_FILE = os.path.join(DATA_DIR, 'encodings.json')
os.makedirs(DATA_DIR, exist_ok=True)

# persistent store: elderId -> list encoding
encodings = {}

# load persisted encodings on startup
if os.path.exists(ENC_FILE):
    try:
        with open(ENC_FILE, 'r') as f:
            encodings = json.load(f)
            # ensure lists are lists of floats
            for k, v in encodings.items():
                encodings[k] = v
    except Exception as e:
        print('failed to load encodings:', e)


def persist_encodings():
    with open(ENC_FILE + '.tmp', 'w') as f:
        json.dump(encodings, f)
    os.replace(ENC_FILE + '.tmp', ENC_FILE)


def save_base64_image(b64, filename):
    # b64 should be raw base64 string without data:image prefix
    data = base64.b64decode(b64)
    im = Image.open(BytesIO(data)).convert('RGB')
    path = os.path.join(DATA_DIR, filename)
    im.save(path)
    return path

@app.route('/register', methods=['POST'])
def register():
    body = request.get_json()
    elderId = str(body.get('elderId'))
    image_b64 = body.get('image_base64')
    if not elderId or not image_b64:
        return jsonify({'error': 'elderId and image_base64 required'}), 400
    path = save_base64_image(image_b64, f'{elderId}.png')
    img = face_recognition.load_image_file(path)
    encs = face_recognition.face_encodings(img)
    if not encs:
        return jsonify({'error': 'no face found'}), 400
    encodings[elderId] = encs[0]
    # convert numpy array to python list if necessary
    try:
        encodings[elderId] = encodings[elderId].tolist()
    except Exception:
        pass
    persist_encodings()
    return jsonify({'status': 'ok', 'elderId': elderId})

@app.route('/register/<elderId>', methods=['DELETE'])
def delete_register(elderId):
    elderId = str(elderId)
    if elderId in encodings:
        encodings.pop(elderId, None)
        # remove image file if exists
        img_path = os.path.join(DATA_DIR, elderId + '.png')
        try:
            if os.path.exists(img_path):
                os.remove(img_path)
        except Exception:
            pass
        persist_encodings()
        return jsonify({'status': 'deleted', 'elderId': elderId})
    else:
        return jsonify({'error': 'not found'}), 404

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

@app.route('/list', methods=['GET'])
def list_registered():
    return jsonify({'registered': list(encodings.keys())})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
