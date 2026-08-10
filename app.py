from flask import Flask
from database.db import get_connection

app = Flask(__name__)

@app.route("/")
def home():
    try:
        connect = get_connection()
        connect.close()
        return "<h2> Chao mung den voi He thong quan ly san pham </h2>"
    except Exception as e:
        return "<h2>Loi ket noi: </h2><p>{e}</p>"

if __name__ == "__main__":
    app.run(debug=True)