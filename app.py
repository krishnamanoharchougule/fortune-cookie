from flask import Flask, request, jsonify, render_template
from script import get_answer

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")  # Serve frontend

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    question = data.get("question", "")
    answer = get_answer(question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
