from flask import Flask, render_template, request, session

import random

app = Flask(__name__)

app.secret_key = "snakewatergun"

choices = {

    "snake": 1,

    "water": -1,

    "gun": 0

}



icons = {

    "snake": "🐍",

    "water": "💧",

    "gun": "🔫"

}

@app.route("/")

def home():

    if "player" not in session:

        session["player"] = 0

        session["computer"] = 0



    return render_template(

        "index.html",

        started=False,

        player_score=session["player"],

        computer_score=session["computer"]

    )

@app.route("/play", methods=["POST"])

def play():

    player_choice = request.form["choice"]
    computer_choice = random.choice(list(choices.keys()))
    you = choices[player_choice]
    computer = choices[computer_choice]

    if computer == you:

        result = "Draw"

        color = "draw"

    elif (computer == -1 and you == 1) or \
         (computer == 1 and you == 0) or \
         (computer == 0 and you == -1):



        result = "You Win!"

        color = "win"

        session["player"] += 1



    else:

        result = "Computer Wins!"

        color = "lose"

        session["computer"] += 1



    return render_template(

        "index.html",

        started=True,

        player_choice=player_choice,

        computer_choice=computer_choice,

        player_icon=icons[player_choice],

        computer_icon=icons[computer_choice],

        result=result,

        color=color,

        player_score=session["player"],

        computer_score=session["computer"]

    )





@app.route("/reset")

def reset():

    session["player"] = 0

    session["computer"] = 0

    return render_template(

        "index.html",

        started=False,

        player_score=0,

        computer_score=0

    )

if __name__ == "__main__":

    app.run(debug=True)