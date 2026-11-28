
from flask import Flask, render_template, jsonify
import socket
from datetime import datetime, timezone

app = Flask(__name__)

@app.route("/")
def home():
    hostname = socket.gethostname()

    return render_template(
        "index.html",
        hostname=hostname,
        server_time=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "server": socket.gethostname(),
        "application": "Flask",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })

if __name__ == "__main__":
    app.run()

