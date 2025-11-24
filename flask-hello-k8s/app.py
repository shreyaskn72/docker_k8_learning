from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def hello():
    return jsonify(message="Hello, world from Flask on Kubernetes!")

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    # Listen on 0.0.0.0 so it works inside containers
    app.run(host="0.0.0.0", port=5000)
