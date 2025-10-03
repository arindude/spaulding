from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'a-random-super-secret-key'

@app.route('/')
def index():
    return render_template('index.html', title="Luxury Student Rental | 83 Spaulding St")

@app.route('/features')
def features():
    return render_template('features.html', title="Property Features | 83 Spaulding St")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        print("--- NEW INQUIRY ---")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Message: {message}")
        print("--------------------")

        flash('Your inquiry has been sent! We will get back to you shortly.', 'success')
        return redirect(url_for('contact'))

    return render_template('contact.html', title="Inquire | 83 Spaulding St")

if __name__ == '__main__':
    app.run(debug=True)
