from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def calc():

    op = request.args.get("op")
    x = request.args.get("x")
    y = request.args.get("y")

    if x is None or y is None or op is None:
        return "calculator online"

    x = int(x)
    y = int(y)

    if op == "plus":
        return str(x + y)

    elif op == "mult":
        return str(x * y)

    return "invalid op"

if __name__ == "__main__":
    app.run()
