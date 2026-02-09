import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
from API.login import auth_bp
from API.employee import auth_bp
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from Database.models import User, Base
from API.product import product_bp


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:Bindugr04%%40@localhost:3306/migrateFlask"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

target_metadata = Base.metadata

app.register_blueprint(auth_bp)
app.register_blueprint(product_bp)

if __name__ == "__main__":
    app.run(debug=True)
