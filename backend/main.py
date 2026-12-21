#Create
# - first_name
# - last_name
# - email

from flask import request, jsonify
from config import app, db
from models import Contact


#run our flask application
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create database tables for our data models
    
    
    app.run(debug=True)