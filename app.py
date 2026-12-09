from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/omoss")
def omoss():
    return render_template("omoss.html")

@app.route("/bestill", methods=["POST", "GET"])
def bestill():
    if request.method == "POST":
        navn = request.form["navn"]
        folk = request.form["folk"]
        return render_template("svar.html", navn = navn, folk = folk)
    return render_template("bestill.html")

@app.route("/priser")
def priser():
    return render_template("prices.html")





if __name__=="__main__":
    app.run(debug = True)