import requests
from flask import Flask
from flask import render_template
import datetime


print(datetime.datetime.month)
app = Flask(__name__)

@app.route("/")
def hello():
    return render_template("index.html",date = datetime.datetime.today())

@app.route("/blog")
def blog():
    response = requests.get("https://api.npoint.io/c790b4d5cab58020d391")
    text = response.json()
    return render_template("blog.html",text = text)

if __name__ == "__main__":
    app.run(debug=True)