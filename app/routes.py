from flask import Blueprint, render_template, request
from .utils.model import predict_waste, load_harm_score

main = Blueprint("main", __name__)

@main.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        if "file" in request.files:
            file = request.files["file"]
            result = predict_waste(file)  # call ML model
            harm_data = load_harm_score(result)
            return render_template("index.html", prediction=result, harm=harm_data)
    return render_template("index.html", prediction=result)