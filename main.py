from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

keyboard = False
mouse = False

@app.route('/')
def home():
    return render_template("dashboard.html")


@app.route('/status')
def status():

    global keyboard, mouse

    keyboard = random.choice([True, False])
    mouse = random.choice([True, False])

    message = "User Active"

    if not keyboard and not mouse:
        message = "User Idle"

    return jsonify({
        "keyboard":keyboard,
        "mouse":mouse,
        "message":message
    })


if __name__ == "__main__":
    app.run(debug=True)