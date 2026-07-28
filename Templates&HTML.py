from doctest import debug
from wsgiref.util import request_uri

from flask import Flask, render_template, redirect,url_for
app = Flask(__name__, template_folder='templates')

@app.route('/')
def index():
    myvalue = 'NeuralNine'
    myresult = 10 + 20
    mylist = [10,20,30,40]
    return render_template('index.html',mylist=mylist, myvalue=myvalue, myresult=myresult)

@app.route('/other')
def other():
    return render_template('other.html',)

@app.route('/redirect_endpoint')
def redirectendpoint():
    return redirect(url_for('other'))

app.route('/filters')
def filters():
    some_text ='KING OF LANKA - RAVANASURA'
    return render_template('other.html',some_text=some_text)

@app.template_filter('reverse_string')
def reverse_string(s):
    return s[::-1]


@app.template_filter('repeat')
def repeat(s,times=2):
    return s * times

@app.template_filter('alternate_case')
def alternate_case(s):
    return ''.join([c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(s)])

if __name__ == '__main__':
    app.run(host = '0.0.0.0', port = '5555', debug= True)
