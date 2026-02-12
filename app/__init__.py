from flask import Flask
from flask_mysqldb import MySQL
from flask_login import LoginManager
from config import Config

# Initialize Extensions
mysql = MySQL()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions with app
    mysql.init_app(app)
    login_manager.init_app(app)

    # Register Blueprints [5]
    from app.auth.routes import auth
    from app.main.routes import main
    app.register_blueprint(auth)
    app.register_blueprint(main)

    return app