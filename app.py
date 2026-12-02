# -*- coding: utf-8 -*-
"""
Email Spam Detector — localhost:8080
Имэйл текст болон зурган (screenshot) анализ хийнэ.
"""
import os, pickle, subprocess, sys, base64, io
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
from pathlib import Path
from flask import Flask, request, jsonify, render_template

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from PIL import Image
from document_text import DocumentInputError, MAX_FILE_BYTES, extract_document_text
from qa import ContextQuestionAnswerer, QAInputError, QAServiceError

try:
    import pytesseract
    pytesseract.get_tesseract_version()
    OCR_AVAILABLE = True
except Exception as e:
    OCR_AVAILABLE = False
    print(f"pytesseract unavailable: {e}")

print(f"OCR горим: {'pytesseract (mon+rus+eng)' if OCR_AVAILABLE else 'байхгүй'}")

MODEL_PATH   = Path("email_model.pkl")
DATASET_PATH = Path("emails.csv")
app = Flask(__name__)
qa_service = ContextQuestionAnswerer()


# ─── загвар ───────────────────────────────────────────────────────────────────
def build_model():
    if not DATASET_PATH.exists():
        print("⚙  Датасет үүсгэж байна...")
        subprocess.run([sys.executable, "generate_dataset.py"], check=True)

    print("⚙  Загвар сургаж байна...")
    df = pd.read_csv(DATASET_PATH)
    X, y = df["text"].fillna("").tolist(), df["label"].tolist()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.15, random_state=42, stratify=y
    )
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=60000, ngram_range=(1, 2),
                                  sublinear_tf=True, min_df=2)),
        ("clf",   LogisticRegression(max_iter=1000, C=5.0, solver="lbfgs",
                                     n_jobs=-1)),
    ])
    pipeline.fit(X_train, y_train)
    preds = pipeline.predict(X_test)
    print(classification_report(y_test, preds, target_names=["Жинхэнэ","Спам"], digits=3))
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(pipeline, f)
    print(f"✓ Загвар хадгалагдлаа → {MODEL_PATH}")
    return pipeline


if MODEL_PATH.exists():
    print("✓ Загвар ачааллаж байна...")
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
else:
    model = build_model()


# ─── OCR helper ───────────────────────────────────────────────────────────────
def extract_text_from_image(pil_img: Image.Image) -> str:
    """Монгол+Орос+Англи хэлээр зургаас текст гаргана."""
    w, h = pil_img.size
    if w < 1000:
        scale = 1000 / w
        pil_img = pil_img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    gray = pil_img.convert("L")
    config = "--psm 6 --oem 3"
    try:
        langs = "mon+rus+eng" if "mon" in pytesseract.get_languages(config="") else "rus+eng"
    except Exception:
        langs = "rus+eng"
    return pytesseract.image_to_string(gray, lang=langs, config=config).strip()


# ─── routes ───────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html", ocr_available=OCR_AVAILABLE)


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    text = (data or {}).get("text", "").strip()
    if not text:
        return jsonify({"error": "Текст хоосон байна"}), 400
    prob  = model.predict_proba([text])[0]
    label = int(prob.argmax())
    return jsonify({
        "label":      "СПАМ / ХУУРАМЧ" if label == 1 else "ЖИНХЭНЭ",
        "is_spam":    label == 1,
        "real_prob":  round(float(prob[0]) * 100, 1),
        "spam_prob":  round(float(prob[1]) * 100, 1),
        "confidence": round(float(prob[label]) * 100, 1),
    })


@app.route("/qa", methods=["POST"])
def answer_question():
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"error": "Хүсэлтийн өгөгдөл буруу байна"}), 400
    try:
        result = qa_service.answer(
            context=data.get("context"),
            question=data.get("question"),
        )
    except QAInputError as e:
        return jsonify({"error": str(e)}), 400
    except QAServiceError as e:
        app.logger.exception("Question-answering request failed")
        return jsonify({"error": str(e)}), 503
    return jsonify(result)


@app.route("/qa/document", methods=["POST"])
def upload_qa_document():
    if request.content_length is not None and request.content_length > MAX_FILE_BYTES + 65536:
        return jsonify({"error": "Файлын хэмжээ 10 MB-аас их байж болохгүй."}), 413
    upload = request.files.get("file")
    if upload is None or not upload.filename:
        return jsonify({"error": "Файл сонгоно уу."}), 400
    try:
        text = extract_document_text(upload.filename, upload.stream.read(MAX_FILE_BYTES + 1))
    except DocumentInputError as e:
        return jsonify({"error": str(e)}), 400
    return jsonify({"text": text})


@app.route("/ocr", methods=["POST"])
def ocr():
    """Base64 зургийг хүлээн авч текст буцаана."""
    data = request.get_json()
    img_b64 = (data or {}).get("image", "")
    if not img_b64:
        return jsonify({"error": "Зураг байхгүй"}), 400

    try:
        header, b64data = img_b64.split(",", 1) if "," in img_b64 else ("", img_b64)
        img_bytes = base64.b64decode(b64data)
        pil_img = Image.open(io.BytesIO(img_bytes)).convert("RGB")

        if OCR_AVAILABLE:
            text = extract_text_from_image(pil_img)
        else:
            # No OCR — return preview image dimensions as info
            text = ""

        return jsonify({
            "text": text.strip(),
            "ocr_available": OCR_AVAILABLE,
            "width": pil_img.width,
            "height": pil_img.height,
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    print(f"\n🚀  http://localhost:{port}  дээр нээгдлээ\n")
    app.run(host="0.0.0.0", port=port, debug=False)
