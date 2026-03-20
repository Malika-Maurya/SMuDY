from flask import Flask, render_template, request, jsonify
import openai
import PyPDF2
import pytesseract
from PIL import Image
import os

app = Flask(__name__)

# 🔑 Add your OpenAI API Key here
openai.api_key = "YOUR_OPENAI_API_KEY"

# -------- TEXT EXTRACTION -------- #

def extract_text(file):
    filename = file.filename

    if filename.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

    elif filename.endswith((".png", ".jpg", ".jpeg")):
        img = Image.open(file)
        return pytesseract.image_to_string(img)

    elif filename.endswith(".txt"):
        return file.read().decode("utf-8")

    return ""

# -------- CHATGPT FUNCTION -------- #

def ask_gpt(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response['choices'][0]['message']['content']

# -------- ROUTES -------- #

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    text = request.form.get("text")

    file = request.files.get("file")

    if file and file.filename != "":
        extracted = extract_text(file)
        if extracted.strip() == "":
            return jsonify({"error": "Please enter a valid file"})
        text = extracted

    if not text or text.strip() == "":
        return jsonify({"error": "Please enter valid text"})

    return jsonify({"text": text})

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    text = data["text"]
    option = data["option"]

    prompts = {
        "summary": f"Summarize in max 10 lines:\n{text}",
        "weightage": f"Give exam weightage analysis:\n{text}",
        "questions": f"Give 6 exam questions (2 short, 2 medium, 2 long):\n{text}",
        "topics": f"Give related and adjacent topics:\n{text}",
        "flashcards": f"Create flashcards with definitions, bullet points, formulas:\n{text}",
        "nextprev": f"Give previous and next topics:\n{text}"
    }

    result = ask_gpt(prompts[option])

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)