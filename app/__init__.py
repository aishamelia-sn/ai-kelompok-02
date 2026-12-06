"""Application factory: create_app() merakit konfigurasi, database, dan blueprint."""
from flask import Flask

from .config import Config
from .database import init_db


def create_app(model_path=None, db_path=None, config_path=None, konselor_token=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    # Argumen opsional dipakai oleh tes agar tidak menyentuh berkas asli
    if model_path: app.config["MODEL_PATH"] = model_path
    if db_path: app.config["DB_PATH"] = db_path
    if config_path: app.config["CONFIG_PATH"] = config_path
    if konselor_token: app.config["KONSELOR_TOKEN"] = konselor_token

    init_db(app)

    from .routes import counselor, pages, screening
    for modul in (pages, screening, counselor):
        app.register_blueprint(modul.bp)
    return app
