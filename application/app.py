from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "AWS DevOps CI/CD Project",
        "developer": "Mahendra Thorat",
        "status": "Running",
        "message": "Application is running locally!",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/about")
def about():
    return jsonify({
        "project": "AWS DevOps Automation",
        "tools_planned": ["Git", "Docker", "Jenkins", "Terraform", "Kubernetes"]
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
