from flask import Flask, request, jsonify
from spellchecker import SpellChecker

# Initialize the spell checker
spell = SpellChecker()

app = Flask(__name__)

# Endpoint to correct text
@app.route('/autocorrect', methods=['POST'])
def autocorrect_text():
    data = request.get_json()
    input_text = data.get('text', '')

    corrected_words = [spell.correction(word) for word in input_text.split()]
    corrected_text = " ".join(corrected_words)

    return jsonify({'corrected_text': corrected_text})

if __name__ == '__main__':
    app.run(debug=True)

