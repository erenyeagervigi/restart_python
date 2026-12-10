from flask import Flask
import random

random_number = random.randint(1, 10)

app = Flask(__name__)

def game(function):
    def wrapper(*args, **kwargs):
        print(random_number)
        guessed_number  = int(kwargs["number"])
        if guessed_number == random_number:
            return "<h1>you guessed the number</h1>"\
                    '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExM3hvOTR4OG03dGRwYnF3ZHZ4cDhjNXo5cHhjaDdvdjI3YXB0M2RjdCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/YsHVkhLdi9af5JTR93/giphy.gif">'
        else:
            if guessed_number > random_number:
                return "<h1>Too high</h1>"\
                        '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnkzM2RyMHRnMDA2cDIza2MxYmkwZ2dmdjY4YnkzM2g4MXJzc2poaSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/KdITbNT2LmbuKbjJAR/giphy.gif">'
            else:
                return "<h1>Too low</h1>"\
                        '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnkzM2RyMHRnMDA2cDIza2MxYmkwZ2dmdjY4YnkzM2g4MXJzc2poaSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/33uwek6YLaoOM56LSI/giphy.gif">'
    return wrapper

@app.route("/")
def hello():
    return "Hello, World!"

@app.route("/guess/<int:number>")
@game
def guess(number):
    return f"guess the {number}"

if __name__ == "__main__":
    app.run(debug=True)