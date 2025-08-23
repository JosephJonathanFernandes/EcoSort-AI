from flask import Flask

def create_app():
    app = Flask(__name__)
    
    from .routes import main
    app.register_blueprint(main)
    
    from .routes.gamification import gamification_bp
    app.register_blueprint(gamification_bp)
    
    return app
