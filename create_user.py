from app import create_app
from extensions import db
from models import User

app = create_app()
with app.app_context():
    db.create_all()
    u = User(username="admin", password="1234")  # adjust fields to match your model
    db.session.add(u)
    db.session.commit()
    print("User created")