from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Home Route
@app.route("/")
def home():
    return render_template("index.html")

# Dynamic Route
@app.route("/hello/<name>")
def hello(name):
    return f"Hello, {name}!"

# Form Handling
@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username")
    return f"Form submitted! Hello {username}"

# JSON API Route
@app.route("/api/data")
def api_data():
    return jsonify({
        "status": "success",
        "message": "API is working",
        "data": [1, 2, 3, 4]
    })

# Run Server
if __name__ == "__main__":
    app.run(debug=True)