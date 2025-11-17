'''
Flask is a web frame work, API testing app.route("/") : whenever you hit the api automatically that function wwill run  app.rout('/<methods>'): you need to run that function
'''

from flask import Flask,request

app = Flask(__name__)

@app.route('/')
def greet():
    return('hello')

@app.route('/apple')
def greet1():
    return('Good morning')

@app.route('/sum',methods=["Post"]) # this API will not work in Google
def greet2():
    n1=10
    n2=20
    return([n1+n2])

@app.route('/add',methods=["Get"]) # http://127.0.0.1:8000/add?num1=20&num2=20
def addition():
    num1=request.args.get("num1")
    num2=request.args.get("num2")
    return([int(num1)+int(num2)])


if __name__== '__main__':
    app.run(host='0.0.0.0',port=8000) 