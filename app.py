import datetime
from flask import Flask

app = Flask(__name__)

@app.route('/test')
def test_function():
    return "Test time %s" % datetime.datetime.now()

if __name__ == '__main__':
    app.run(debug=True)