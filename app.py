from flask import Flask
from config import SECRET_KEY
from models.database import init_db
from routes.clients import bp as clients_bp
from routes.reports import bp as reports_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = SECRET_KEY
    app.register_blueprint(clients_bp)
    app.register_blueprint(reports_bp)
    with app.app_context():
        init_db()
    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5001, host='0.0.0.0')
