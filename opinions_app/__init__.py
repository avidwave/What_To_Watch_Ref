# what_to_watch/__init__.py
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from settings import Config

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Импорты модулей приложения — САМЫМИ ПОСЛЕДНИМИ!
from . import models, forms, error_handlers, cli_commands, views

if __name__ == '__main__':
    app.run()
