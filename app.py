from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/canvas")
def canvas():
    return jsonify({
        "message": "Hello from Render!"
    })