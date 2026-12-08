import os

class Config:
    SECRET_KEY = os.environ.get('a5ad8eb0a60087e6a0516a0a6e871249')
    SQLALCHEMY_DATABASE_URI = 'sqlite:///sms_app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    AFRICASTALKING_USERNAME = "sandbox"
    AFRICASTALKING_API_KEY = "CWOmXq5SN"