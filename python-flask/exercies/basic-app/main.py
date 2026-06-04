from flask import Flask


app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Hello, World!</h1><p>Welcome to your basic Flask app.</p><p>Next paragraph.</p>"


# app.run(debug=True)