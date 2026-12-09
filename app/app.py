"""HTTP-приложение для проверки CI-конвейера."""

from flask import Flask, jsonify


def create_app():
    """Создать и настроить Flask-приложение."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Вернуть состояние приложения."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Вернуть сведения о службе."""
        return jsonify(service="devops-ci-app", version="1.1.0-korotaev", status="running")

    return application


app = create_app()
