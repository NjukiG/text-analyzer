from flask import Flask, request, jsonify

app = Flask(__name__)

# ...existing code...


@app.route("/")
def home():
    return "<h1>Text Analyzer API</h1><p>Send a POST request to /analyze with JSON {'text': 'your text here'}.</p>"


# ...existing code...


@app.route("/analyze", methods=["POST"])
def analyze_text():
    data = request.get_json()
    text = data.get("text", "")

    word_count = len(text.split())
    character_count = len(text)

    return jsonify(
        {
            "original_text": text,
            "word_count": word_count,
            "character_count": character_count,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
