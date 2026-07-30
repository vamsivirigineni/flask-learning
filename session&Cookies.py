from http.client import responses

from flask import Flask, render_template, session, make_response, request, flash
from pyexpat.errors import messages

app = Flask(__name__,template_folder = 'templates')
app.secret_key = 'SOME KEY'


@app.route('/')
def index():
    return render_template('index3.html',message='Index')

@app.route('/set_data')
def set_data():
    session['name'] = 'RAMA'
    session['age'] = 39
    return render_template('index3.html',message='Session data set.')

@app.route('/get_data')
def get_data():
    if 'name' in session.keys() and 'age' in session.keys():
        name = session['name']
        age = int(session['age'])
        return render_template('index3.html', message=f'name:{name},age:{age}')
    else:
        return render_template('index3.html', message='no session found')

@app.route('/clear_session')
def clear_session():
    session.clear()
    return render_template('index3.html', message='session cleared')

@app.route('/set_cookie')
def set_cookie():
    response = make_response(render_template(template_name_or_list='index3.html',message='Cookie set.'))
    response.set_cookie('cookie_name','cookie_value')
    return response

@app.route('/get_cookie')
def get_cookie():
    cookie_value = request.cookies['cookie_name']
    return render_template('index3.html',message=f'cookie Value:{cookie_value}')

@app.route('/remove_cookie')
def remove_cookie():
    response = make_response(render_template(template_name_or_list='index3.html', message='Cookie removed.'))
    response.set_cookie('cookie_name', expires=0)
    return response

@app.route('/login', methods=["GET", 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    elif request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'vamsivirigineni' and password == '1234lord@':
            flash('successful login')
            return render_template('index3.html', message='')
        else:
            flash('Login failed')
            return render_template('index3.html', message='')

if __name__ == '__main__':
    app.run(host='0.0.0.0',port='3752',debug=True)