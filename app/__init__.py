import os
from flask import Flask
from .config import Config
from .models import init_db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(os.path.join(os.path.dirname(__file__), "data"), exist_ok=True)
    init_db(app.config["DATABASE_PATH"])

    from .routes.main import main_bp
    from .routes.admission import admission_bp
    from .routes.performance import performance_bp
    from .routes.career import career_bp
    from .routes.management import management_bp
    from .routes.resume import resume_bp
    from .routes.learning import learning_bp
    from .routes.interview import interview_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(admission_bp)
    app.register_blueprint(performance_bp)
    app.register_blueprint(career_bp)
    app.register_blueprint(management_bp)
    app.register_blueprint(resume_bp)
    app.register_blueprint(learning_bp)
    app.register_blueprint(interview_bp)

    return app
