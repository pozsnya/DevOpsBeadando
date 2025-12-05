from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello DevOps! Az én nevem Porvázsnyik Ferenc Dávid! A Neptun kódom pedig: FFL85L!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
