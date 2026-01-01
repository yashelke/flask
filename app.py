# from flask import Flask,render_template
from flask import *

from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/",methods=['GET','POST'])
def home():
    # return render_template("home.html")
    username = request.args.get("username")
    age = request.args.get("age")
    return render_template("home.html",username=username,age=age)


    



if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)