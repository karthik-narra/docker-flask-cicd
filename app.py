from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    name = os.getenv("APP_NAME", "Docker Flask App")
    return f"Welcome to {name}!"

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
