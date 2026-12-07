
from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

@app.route('/success/<username>')
def success(username):
    return 'Welcome %s!' % username

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        user = request.form['username']
        password = request.form['password']

        if user == 'admin' and password == '12345':
            return redirect(url_for('success', username=user))
        else:
            return 'Username atau Password salah!'

    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
