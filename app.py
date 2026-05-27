from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return "Index Page"


@app.route("/hello")
def hello():
    return "Hello, World!"


@app.route("/user/<name>")
def user(name):
    return f"User: {name}"


@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/apple")
def apple():
    return render_template("apple.html")


@app.route("/page")
def page():
    x = {
        "name": "John",
        "age": 30,
        "city": "New York"
    }
    return render_template("page.html", x=x)


@app.route("/double")
def double():
    return render_template("double.html", result=None)


@app.route("/predict", methods=["POST"])
def predict():
    number = request.form.get("number", "0")
    try:
        value = float(number)
        result = value * 2
    except ValueError:
        result = "Invalid input"
    return render_template("double.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
