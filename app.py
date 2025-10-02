from flask import Flask, request, jsonify
from docx import Document
import tempfile

app = Flask(__name__)

@app.route('/extrair-nome', methods=['POST'])
def extrair_nome():
    if 'file' not in request.files:
        return jsonify({'error': 'Arquivo não enviado'}), 400

    file = request.files['file']

    with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp:
        file.save(tmp.name)
        doc = Document(tmp.name)

    nome = None
    for para in doc.paragraphs:
        if "Nome do candidato" in para.text:
            nome = para.text.split(":")[-1].strip()
            break

    return jsonify({"nome_candidato": nome})

@app.route('/')
def home():
    return "API de extração de nome do candidato está rodando!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
