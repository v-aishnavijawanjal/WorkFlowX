
from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)


# Home route
@app.route("/")
def home():
    return jsonify({
        "application": "WorkFlowX",
        "service": "Flask Microservice",
        "status": "Running",
        "message": "Welcome to WorkFlowX Flask Service"
    })


# Health check route
@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Flask service is working properly"
    })


# Notification route
@app.route("/notifications")
def notifications():
    return jsonify({
        "notifications": [
            "New task assigned",
            "Project deadline approaching",
            "Task completed successfully"
        ]
    })


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True, port=5001)
