"""
Main entry point for Waste Segregation AI application
"""

import os
from src.core.application import get_application
from src.web.routes import main as main_blueprint

def create_app():
    """Create and configure the Flask application"""
    # Initialize application
    app = get_application()

    # Register blueprints
    app.register_blueprints({
        'main': main_blueprint
    })

    return app.get_flask_app()

if __name__ == '__main__':
    # Create application
    flask_app = create_app()

    # Run the application
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', 5000))

    print(f"Starting Waste Segregation AI on {host}:{port}")
    print(f"Environment: {os.getenv('FLASK_ENV', 'development')}")

    flask_app.run(host=host, port=port, debug=os.getenv('DEBUG', 'false').lower() == 'true')
