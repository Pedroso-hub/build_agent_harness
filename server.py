from flask import Flask
from flask import request
import json

app = Flask(__name__)

@app.route("/", methods=["POST"])
def multiply():
    obj = request.get_json()
    print(obj)
    return str(obj["num1"]*obj["num2"])





