import subprocess
import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/ping")
def ping():
    # Intentionally vulnerable: user-controlled host flows into a shell.
    host = request.args.get("host", "127.0.0.1")
    out = subprocess.check_output("ping -c 1 " + host, shell=True)
    return out


@app.route("/load", methods=["POST"])
def load():
    # Intentionally vulnerable: unsafe YAML load on request body.
    data = yaml.load(request.data)
    return jsonify({"loaded": str(data)})


@app.route("/")
def index():
    return "dogfood-flask: intentionally vulnerable sample app"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
