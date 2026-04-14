from flask import Flask, render_template, request
import re

app = Flask(__name__)

# Regular Expression for Email Validation
EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    color = ""

    if request.method == 'POST':
        email = request.form.get('email')

        if email and re.match(EMAIL_REGEX, email):
            message = "Valid Email Address ✅"
            color = "green"
        else:
            message = "Invalid Email Address ❌"
            color = "red"

    return render_template('index.html', message=message, color=color)

if __name__ == '__main__':
    print("Starting Flask Server...")
    app.run(debug=True, host='127.0.0.1', port=5000)