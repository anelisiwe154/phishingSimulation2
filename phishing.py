from flask import Flask , request, render_template

phishing = Flask(__name__)

@phishing.route('/')
def home():
    return render_template('index.html')

@phishing.route('/submit', methods=['POST'])
def submit():
    username =request.form['username']
    password =request.form['password']

    return f'Username: {username}, Password: {password}'


if __name__== '__main__':
    phishing.run(debug=True)

    