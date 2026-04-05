from flask import Flask, render_template, request, redirect

app = Flask(__name__)

users = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    users.append(name)
    return redirect('/dashboard')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', users=users)

if __name__ == '__main__':
    app.run(debug=True)