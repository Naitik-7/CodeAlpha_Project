from flask import Flask, request,render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    username = request.form['username']
    password = request.form['username']

    return f'Username: {username},Password:{password}'

if__name__=='__main__':
app.run(debug=True)