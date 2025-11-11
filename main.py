from flask import Flask, render_template , request
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    context = {
        'prenom': 'Hicham', 
        'cours': [],
        'aujourdhui': datetime.now()
    }
    return render_template("hello.html", **context)

@app.route('/bonjour/', methods=['GET'])
@app.route('/bonjour/<name>', methods=['GET'])  
def bonjour(name=""): 
    cours = ["Flask", "Jinja", "HTTP"]
    context = {
        'prenom': name,
        'cours': cours,
        'aujourdhui': datetime.now()
    }
    return render_template("hello.html", **context)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    return f'''
        <html>
            <body>
                <h1>Form Submitted!</h1>
                <p>Name: {name}</p>
                <p>Email: {email}</p>
                <a href="/">Go Back</a>
            </body>
        </html>
    '''
