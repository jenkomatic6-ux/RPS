from flask import Flask, render_template, request
import random
import requests

app = Flask(__name__)


@app.route("/", methods = ["GET"])
def index():

    return  render_template("index.html",spr = "Karkoli")


@app.route("/calcLove", methods = ["POST"])
def calcLove():
    solci=["david","jošt","voranc","luka","vid"]
    tmp= dict(request.form)
    ime1= tmp.get("ime1").lower()
    ime2= tmp.get("ime2").lower()
    r= f"{ime1} + {ime2} = {random.randint(0,100)}%"

    if len(ime1) == 0 or len(ime2) == 0:
        r = f"{ime1} + {ime2} = 0%"

    if ime1 == "matic" or ime2 == "matic":
        r = f"{ime1} + {ime2} = {random.randint(90,100)}%"

    if ime1 in solci or ime2 in solci:
         r = f"{ime1} + {ime2} = {random.randint(0,5)}%"



    return render_template("index.html",rezultat = r)


@app.route("/dog", methods = ["GET"])
def dog():
    baseUrl= "https://dog.ceo/api/breeds/image/random"
    klic = requests.get(baseUrl)


    podatki = klic.json().get("message")
   
    return  render_template("dog.html",url = podatki)

app.run(debug= True)