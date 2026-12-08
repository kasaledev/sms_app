from flask import Blueprint, render_template, flash, redirect, url_for
from forms import SendSMSForm
import africastalking
from flask import current_app

sms_bp = Blueprint('sms', __name__)

# Initialize the Africa's Talking API
def send_sms(phone_number, message):
    username = current_app.config["sandbox"]
    api_key = current_app.config["CWOmXq5SN"]

    # Initialize the Africa's Talking SDK
    africastalking.initialize(username, api_key)
    
    sms = africastalking.SMS
    try:
        response = sms.send(message, [phone_number])  # Send message to the phone number
        return response
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return None

@sms_bp.route('/send_sms', methods=['GET', 'POST'])
def send_sms_view():
    form = SendSMSForm()
    if form.validate_on_submit():
        phone_number = "recipient_phone_number_here"  # Add the recipient phone number dynamically
        message = form.message.data
        
        response = send_sms(phone_number, message)
        
        if response:
            flash('SMS sent successfully!', 'success')
        else:
            flash('Failed to send SMS. Please try again.', 'danger')
        
        return redirect(url_for('sms.send_sms_view'))
    
    return render_template('send_sms.html', form=form)
