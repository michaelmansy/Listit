#Create
# - first_name
# - last_name
# - email

from flask import request, jsonify
from config import app, db
from models import Contact



#first route
@app.route('/contacts', methods=["GET"])
def get_contacts():
    contacts = Contact.query.all()
    json_contacts = list(map(lambda x: x.to_json(), contacts))
    return jsonify({"contacts": json_contacts})


#Route to create a new contact
@app.route('/create_contact', methods=["POST"])
def create_contact():
    first_name = request.json.get('firstName')
    last_name = request.json.get('lastName')
    email = request.json.get('email')

    # Check if all are provided
    if not first_name or not last_name or not email:
        return(
            jsonify({"messgae" : "You must provide all fields"}), 400
        )

    # now create the contact if all good

    # Add it to the database


#run our flask application
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create database tables for our data models
    app.run(debug=True)