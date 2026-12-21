# import the db variable from config.py
from config import db

# define the data and their types
class Contact(db.model):
    id = db.column(db.integer, primary_key=True)
    first_name = db.column(db.string(80), unique=False, nullable=False)
    last_name = db.column(db.string(80), unique=False, nullable=False)
    email = db.column(db.string(120), unique=False, nullable=False)


    # convert the data to json to be able to communicate with the API
    def to_json(self):
        return {
           "id": self.id,
           "firstName": self.first_name,
           "lastName": self.last_name,
           "email": self.email
        }

