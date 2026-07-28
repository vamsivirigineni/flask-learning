from doctest import debug
from wsgiref.util import request_uri

from flask import Flask, request, make_response
app = Flask(__name__)

@app.route('/')
def index():
    return 'Hello World'

@app.route('/hello1')
def hello1():
    responce = make_response('Hello World\n')
    responce.status_code = 202
    responce.headers['content-type'] = 'text/octet-stream'
    return responce

@app.route('/hello', methods = ['GET','POST'])
def hello():
    if request.method == 'GET':
        return 'You made a GET request\n'
    elif request.method == 'POST':
        return 'You made a POST request\n'
    else:
        return 'You will never see this message\n'

@app.route('/greet/<name>')
def greet(name):
    return f'Hello {name}'

@app.route('/handle_url_params')
def handle_params():
    '''return str(request.args)'''
    if 'greeting' in request.args.keys() and 'name' in request.args.keys():
        greeting = request.args.get('greeting')
        name = request.args.get('name')
        return f'{greeting},{name}'
    else:
        return 'some parameters are missing'

@app.route('/add/<int:number1>/<int:number2>')
def add(number1,number2):
    return f"{number1} + {number2} = {number1 + number2}"

if __name__ == '__main__':
    app.run(host = '0.0.0.0',port = '5555', debug= True)

