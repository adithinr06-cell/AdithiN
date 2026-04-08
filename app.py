from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    session['name'] = request.form.get('name')
    session['email'] = request.form.get('email')
    session['phone'] = request.form.get('phone')
    session['password'] = request.form.get('password')

    return redirect(url_for('dashboard'))

@app.route('/dashboard')
def dashboard():
    if 'name' in session:
        return render_template('dashboard.html',
                               name=session['name'],
                               email=session['email'],
                               phone=session['phone'])
    return redirect(url_for('form'))

@app.route('/edit')
def edit():
    return render_template('form.html',
                           name=session.get('name', ''),
                           email=session.get('email', ''),
                           phone=session.get('phone', ''),
                           password=session.get('password', ''))

if __name__ == '__main__':
    app.run(debug=True)