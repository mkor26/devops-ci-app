# devops-ci-app

Учебное Flask-приложение для практической работы № 10.

Pylint → pytest → Docker build → smoke-test → GHCR.

Проверки выполняются в Pull Request. Только push в `main` публикует образ `ghcr.io/mkor26/devops-ci-app` с тегами `latest` и полного SHA. Проверка жизнеспособности доступна по `/health`.
