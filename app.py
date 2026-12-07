
from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)


# Home API
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "CloudOps Automation Platform",
        "message": "Application is running!",
        "status": "success"
    }), 200


# Health Check API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "application": "CloudOps Automation Platform"
    }), 200


# Run application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
