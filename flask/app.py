from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hello, world!</h1>"\
            '<img src = "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdnd3MDcxem5zamxlYmYyZWgzZGMyemRrcnM1ZTFmdWE4c3NxdHE3cyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/neyNdYtCdcfUdWCS9L/giphy.gif">'

def make_bold(func):
    def wrapper():
        return "<b>" + func() + "</b>"
    return wrapper

def emphazise(func):
    def wrapper():
        return "<em>" + func() + "</em>"
    return wrapper

@app.route("/bye")
@make_bold
@emphazise
def bye():
    return "Bye, World!"

@app.route("/<name>")
def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    app.run(debug=True)