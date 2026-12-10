from flask import Flask,render_template
import requests

app = Flask(__name__)



@app.route('/')
def greet():
    return "hello there!"

@app.route('/guess/<name>')
def guess(name):
    response = requests.get("https://api.agify.io", params={"name": name}).json()
    response_gender = response = requests.get("https://api.genderize.io", params={"name": name}).json()
    return render_template("guess.html",name=name,age=response['age'],gender=response_gender['gender'])

if __name__=='__main__':
    app.run(debug=True)