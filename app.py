import numpy as np
from flask import Flask, request, render_template
import pickle

app = Flask(__name__)

# Load trained model
with open("models.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/aboutUs", methods=["GET"])
def about_us():
    return render_template("aboutUs.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get form data
        name = request.form.get("name")
        email = request.form.get("email")

        age = float(request.form.get("age"))
        trestbps = float(request.form.get("bloodPressure"))
        chol = float(request.form.get("cholesterol"))
        exang = float(request.form.get("exercise"))
        cp = float(request.form.get("pain"))
        thalach = float(request.form.get("heartRate"))

        # Prepare input (ORDER MATTERS)
        input_data = np.array([[
            age,
            trestbps,
            chol,
            exang,
            cp,
            thalach
        ]])

        prediction = model.predict(input_data)[0]

        # Human-readable result
        if prediction == 1:
            result = "⚠️ High Risk of Cardiac Arrest"
        else:
            result = "✅ Low Risk of Cardiac Arrest"

        return render_template(
            "result.html",
            name=name,
            email=email,
            result=result
        )

    except Exception as e:
        return render_template(
            "result.html",
            name="",
            email="",
            result=f"Error: {str(e)}"
        )

if __name__ == "__main__":
    app.run(debug=True)
