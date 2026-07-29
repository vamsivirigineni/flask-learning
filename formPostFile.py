from doctest import debug
from wsgiref.util import request_uri

from flask import Flask, request, render_template
app = Flask(__name__, template_folder='templates')

@app.route('/', methods=['GET','POST'])
def index1():
    if request.method == 'GET':
        return render_template('index1.html')
    elif request.method == 'POST':
        Username = request.form.get('Username')
        Password = request.form.get('Password')
    if Username == 'Vamsi_Virigineni' and Password == '123456':
        return 'Success'
    else:
        return 'FAILED😞'

@app.route('/file_upload',  methods=['POST'])
def file_uplaod():
    return ""

if __name__ == '__main__':
    app.run(host = '0.0.0.0', port = '5556', debug=True)