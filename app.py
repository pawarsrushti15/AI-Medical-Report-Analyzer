import os
import markdown
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from utils.ocr import extract_text
from utils.ai import analyze_report

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def index():

    image_path = None
    extracted_text = None
    ai_report = None

    if request.method == "POST":

        file = request.files["image"]

        if file.filename != "":

            filename = secure_filename(file.filename)

            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

            file.save(filepath)

            image_path = filepath.replace("\\", "/")

            extracted_text = extract_text(filepath)

            ai_report = markdown.markdown(analyze_report(extracted_text))
    return render_template(
        "index.html",
        image_path=image_path,
        extracted_text=extracted_text,
        ai_report=ai_report,
    )


if __name__ == "__main__":
    app.run(debug=True)