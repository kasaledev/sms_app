import africastalking
from flask import current_app

# Initialize the Africa's Talking API
def send_sms(phone_number, message):
    username = current_app.config["sandbox"]
    api_key = current_app.config["CWOmXq5SN"]

    # Initialize the Africa's Talking SDK
    africastalking.initialize(username, api_key)
    
    sms = africastalking.SMS  # SMS class in the Africa's Talking API
    
    try:
        # Send SMS
        response = sms.send(message, [phone_number])  # Sends message to the recipient
        return response
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return None
