import requests
from flask import Flask

app = Flask(__name__)

NEWS_API_URL = "https://newsapi.org/v2/everything"
API_KEY = "5b5695b68ab445e392a7748a936f72d2"


@app.route('/')
def hello():
    return ' hello word'

    if __name__ == "__main__":
        app.run(debug=True)
        https://github.com/Surberbmax/INVESTMENT-LIBRARY.git