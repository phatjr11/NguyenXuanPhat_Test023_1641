from flask import Flask, render_template, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

# Initialize all ciphers
caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayFairCipher()
transposition_cipher = TranspositionCipher()

# router routes for home page
@app.route("/")
def home():
    return render_template('index.html')

# router routes for each cipher page
@app.route("/caesar")
def caesar():
    return render_template('caesar/index.html')

@app.route("/vigenere")
def vigenere():
    return render_template('vigenere/index.html')

@app.route("/playfair")
def playfair():
    return render_template('playfair/index.html')

@app.route("/railfence")
def railfence():
    return render_template('railfence/index.html')

@app.route("/transposition")
def transposition():
    return render_template('transposition/index.html')

# Fallback classic routes for Caesar
@app.route("/encrypt", methods=['POST'])
def caesar_encrypt_classic():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    encrypted_text = caesar_cipher.encrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"

@app.route("/decrypt", methods=['POST'])
def caesar_decrypt_classic():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    decrypted_text = caesar_cipher.decrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"


# --- MODERN AJAX API ENDPOINTS FOR THE DASHBOARD ---

# CAESAR
@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt_api():
    data = request.json
    plain_text = data.get('plain_text', '')
    key = int(data.get('key', 0))
    encrypted_text = caesar_cipher.encrypt_text(plain_text, key)
    return jsonify({'result': encrypted_text})

@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt_api():
    data = request.json
    cipher_text = data.get('cipher_text', '')
    key = int(data.get('key', 0))
    decrypted_text = caesar_cipher.decrypt_text(cipher_text, key)
    return jsonify({'result': decrypted_text})


# VIGENERE
@app.route("/api/vigenere/encrypt", methods=["POST"])
def vigenere_encrypt_api():
    data = request.json
    plain_text = data.get('plain_text', '')
    key = data.get('key', '')
    encrypted_text = vigenere_cipher.vigenere_encrypt(plain_text, key)
    return jsonify({'result': encrypted_text})

@app.route("/api/vigenere/decrypt", methods=["POST"])
def vigenere_decrypt_api():
    data = request.json
    cipher_text = data.get('cipher_text', '')
    key = data.get('key', '')
    decrypted_text = vigenere_cipher.vigenere_decrypt(cipher_text, key)
    return jsonify({'result': decrypted_text})


# RAIL FENCE
@app.route("/api/railfence/encrypt", methods=["POST"])
def railfence_encrypt_api():
    data = request.json
    plain_text = data.get('plain_text', '')
    key = int(data.get('key', 1))
    encrypted_text = railfence_cipher.rail_fence_encrypt(plain_text, key)
    return jsonify({'result': encrypted_text})

@app.route("/api/railfence/decrypt", methods=["POST"])
def railfence_decrypt_api():
    data = request.json
    cipher_text = data.get('cipher_text', '')
    key = int(data.get('key', 1))
    decrypted_text = railfence_cipher.rail_fence_decrypt(cipher_text, key)
    return jsonify({'result': decrypted_text})


# PLAYFAIR
@app.route("/api/playfair/matrix", methods=["POST"])
def playfair_matrix_api():
    data = request.json
    key = data.get('key', '')
    matrix = playfair_cipher.create_playfair_matrix(key)
    return jsonify({'matrix': matrix})

@app.route("/api/playfair/encrypt", methods=["POST"])
def playfair_encrypt_api():
    data = request.json
    plain_text = data.get('plain_text', '')
    key = data.get('key', '')
    matrix = playfair_cipher.create_playfair_matrix(key)
    encrypted_text = playfair_cipher.playfair_encrypt(plain_text, matrix)
    return jsonify({
        'result': encrypted_text,
        'matrix': matrix
    })

@app.route("/api/playfair/decrypt", methods=["POST"])
def playfair_decrypt_api():
    data = request.json
    cipher_text = data.get('cipher_text', '')
    key = data.get('key', '')
    matrix = playfair_cipher.create_playfair_matrix(key)
    decrypted_text = playfair_cipher.playfair_decrypt(cipher_text, matrix)
    return jsonify({
        'result': decrypted_text,
        'matrix': matrix
    })


# TRANSPOSITION
@app.route("/api/transposition/encrypt", methods=["POST"])
def transposition_encrypt_api():
    data = request.json
    plain_text = data.get('plain_text', '')
    key = int(data.get('key', 1))
    encrypted_text = transposition_cipher.encrypt(plain_text, key)
    return jsonify({'result': encrypted_text})

@app.route("/api/transposition/decrypt", methods=["POST"])
def transposition_decrypt_api():
    data = request.json
    cipher_text = data.get('cipher_text', '')
    key = int(data.get('key', 1))
    decrypted_text = transposition_cipher.decrypt(cipher_text, key)
    return jsonify({'result': decrypted_text})


# main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)