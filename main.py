#6-misol
from flask import Flask

app = Flask(__name__)

@app.route('/add')
def add():
    return f"2 + 2 = 4"


@app.route('/sub')
def sub():
    return f"5 - 3 = 2"


@app.route('/mul')
def mul():
    return f"3 * 3 = 9"
