from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS


# initialize the Flask application
app = Flask(__name__)
CORS(app)


# initilaize some things for DB
# sqllite file location
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mydatabase.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# create the DB instance which gives access to the DB we specified above
db = SQLAlchemy(app)