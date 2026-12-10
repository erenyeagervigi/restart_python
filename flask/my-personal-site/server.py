from flask import Flask
from flask import render_template
import datetime


print(datetime.datetime.month)
app = Flask(__name__)

@app.route("/")
def hello():
    return render_template("index.html",date = datetime.datetime.today())

if __name__ == "__main__":
    app.run(debug=True)