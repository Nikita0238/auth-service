
# Auth System (Final)

## Реализовано:
- Регистрация / Login / Logout
- Update profile
- Soft delete
- JWT аутентификация
- RBAC авторизация
- Admin API (назначение ролей)
- Mock endpoint (/orders)

## Проверки:
- 401 — не авторизован
- 403 — нет прав

## Запуск:
pip install django djangorestframework pyjwt
python manage.py migrate
python manage.py runserver

## Тестовые данные:
запустить:
python manage.py shell < seed.py
