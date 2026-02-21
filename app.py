import requests
from flask import Flask, render_template

app = Flask(__name__)

NEWS_API_URL = "https://newsapi.org/v2/everything"
API_KEY = "5b5695b68ab445e392a7748a936f72d2"


@app.route("/")
def index():
    params = {
        "q": "stock market"
        "apikey": 5b5695b68ab445e392a7748a936f72d2,
        "language": "en"
    }
    response = requests.get(NEWS_API_URL, params=params)
    data = response.json()
    articles = data["articles"]
    return render_template("homepage.html", articles=articles)

    if __name__ == "__main__":
        app.run(debug=True)