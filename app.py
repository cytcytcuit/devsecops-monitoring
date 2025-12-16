import logging
import requests
from flask import Flask
from datetime import datetime

app = Flask(__name__)

ELASTIC_URL = "http://localhost:9200/app-logs/_doc"

class ElasticsearchHandler(logging.Handler):
    def emit(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "service": "flask-app"
        }
        try:
            requests.post(
                ELASTIC_URL,
                json=log_entry,
                headers={"Content-Type": "application/json"},
                timeout=1
            )
        except Exception:
            pass

logger = logging.getLogger("app")
logger.setLevel(logging.INFO)
logger.addHandler(ElasticsearchHandler())

@app.route("/")
def home():
    logger.info("User accessed home page")
    return "Hello DevSecOps"

@app.route("/login")
def login():
    logger.warning("Failed login attempt")
    return "Login failed"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
