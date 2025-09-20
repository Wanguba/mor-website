from flask import Flask, request
from flask_mail import Mail, Message

app = Flask(__name__)

# =========================
# Email Configuration
# =========================
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'eliudmor@gmail.com'
app.config['MAIL_PASSWORD'] = 'lemo mdga bnpq sot'  # Gmail App Password
app.config['MAIL_DEFAULT_SENDER'] = 'eliudmor@gmail.com'

mail = Mail(app)

# =========================
# Routes
# =========================
@app.route('/')
def home():
    return "✅ Backend running for Mor Events!"

# -------------------------
# Booking form
# -------------------------
@app.route('/book', methods=['POST'])
def book_service():
    try:
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        service = request.form['service']
        date = request.form['date']
        details = request.form['details']

        msg = Message(
            subject=f"New Booking: {service}",
            recipients=["eliudmor@gmail.com"],
            body=f"""
        New booking received:

        Name: {name}
        Email: {email}
        Phone: {phone}
        Service: {service}
        Event Date: {date}
        Details: {details}
        """
        )
        mail.send(msg)
        return "✅ Booking submitted successfully!"
    except Exception as e:
        return f"❌ Booking failed: {str(e)}"

# -------------------------
# Contact form
# -------------------------
@app.route('/contact', methods=['POST'])
def contact():
    try:
        name = request.form['name']
        email = request.form['email']
        subject = request.form['subject']
        message = request.form['message']

        msg = Message(
            subject=f"Contact Form: {subject}",
            recipients=["eliudmor@gmail.com"],
            body=f"""
        New contact form message:

        Name: {name}
        Email: {email}
        Subject: {subject}
        Message: {message}
        """
        )
        mail.send(msg)
        return "✅ Message sent successfully!"
    except Exception as e:
        return f"❌ Message failed: {str(e)}"

# =========================
# Run
# =========================
if __name__ == '__main__':
    app.run(debug=True)


