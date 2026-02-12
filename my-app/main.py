# Generate a basic boilerplate code for flask application
from flask import Flask, render_template, redirect, url_for, request
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', username="Dhiraj")

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/products')
def products():
    return render_template('products.html', productlist=["Laptop", "Smartphone", "Tablet"])

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Here you can add logic to handle login form submission
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        # if email is equal to dhiraj.kumar@gmail.com and password is equal to 123456 then redirect to home page
        if email == 'dhiraj.kumar@gmail.com' and password == '123456':
            return redirect(url_for('home'))
        else:
            return "Invalid email or password"
    return render_template('login-new.html')


if __name__ == '__main__':
    app.run(debug=True, port=8000)