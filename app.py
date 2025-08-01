from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "FreshMart Voice Assistant is live."

if __name__ == "__main__":
    app.run(debug=True)
