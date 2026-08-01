from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/canvas")
def canvas():
    print("Canvas endpoint hit")
    return jsonify({
        "message": "Hello from Render!"
    })