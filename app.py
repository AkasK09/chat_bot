from flask import Flask
from flask_cors import CORS
from routes.chat_routes import chat_bp
from utils.config import initialize_config

def create_app():
    app = Flask(__name__)
    CORS(app)  # Enable CORS for frontend

    # Initialize environment config
    initialize_config()

    # Register routes
    app.register_blueprint(chat_bp, url_prefix='/api')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
