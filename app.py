from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for flashing messages

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    # For simplicity, just flash a success message
    if name and email and message:
        flash('Thank you for your message, ' + name + '!')
    else:
        flash('Please fill out all fields.')

    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
