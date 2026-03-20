from flask import Flask, render_template , request
import datetime
app = Flask(__name__)

@app.route("/")
def home():
    current_time = datetime.datetime.now()
    return render_template("index.html")

@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name)

if __name__ == "__main__":
    app.run(debug=True)
