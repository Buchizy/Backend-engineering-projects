from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")                 # Homepage
def home():
    return render_template("index.html")

@app.route("/result", methods=["POST"])   # Form submission
def result():
    num1 = float(request.form.get("num1"))
    num2 = float(request.form.get("num2"))
    operation = request.form.get("operation")

    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    else:
        result = "Invalid operation"

    return render_template(
        "result.html",
        result=result,
        num1=num1,
        num2=num2,
        operation=operation
    )

if __name__ == "__main__":
    app.run(debug=True)



    