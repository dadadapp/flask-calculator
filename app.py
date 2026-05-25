from flask import Flask, request

app = Flask(__name__)

@app.route("/")

def calc():

    op = request.args.get("op")

    x = int(request.args.get("x"))

    y = int(request.args.get("y"))

    if op == "plus":

        return str(x + y)

    elif op == "mult":

        return str(x * y)

    return "invalid op"

if __name__ == "__main__":

    app.run()
