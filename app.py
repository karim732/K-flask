from flask import Flask
from flask_cors import CORS
from config import Config
from database.db import db
from routes.auth_routes import auth_bp
from extensions import bcrypt, jwt


app = Flask(__name__)

CORS(app, resources={r"/*": {"origins": "http://localhost:5173"}}, supports_credentials=True)

app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
jwt.init_app(app)
# register routes
app.register_blueprint(auth_bp, url_prefix="/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7000, debug=True)
