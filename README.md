## Описание проекта
REST API для управления проекта магазина продуктов.

**Основные возможности:**
- Управление категориями и подкатегориями товаров (CRUD) в админ‑панели.
- Управление продуктами (CRUD) в админ‑панели.
- Работа с корзиной:
  - добавление продуктов;
  - изменение количества;
  - удаление товаров;
  - очистка корзины.
- Разделение прав доступа: все действия с корзиной может выполнять только её владелец.
- Аутентификация по JWT‑токену.

## Стек технологий
- **Python 3.13**
- **Django 6.0**
- **Django REST Framework**
- **Simple JWT** (аутентификация)
- **SQLite**
- **pytest**

## Установка и запуск

### 1. Клонирование репозитория
```bash
git clone https://github.com/BocharnikovSergey/grocery_store.git
cd grocery_store
```

### 2. Создание виртуального окружения
Cоздать и активировать виртуальное окружение:

* Если у вас Linux/macOS
```bash
    python3 -m venv env
    source env/bin/activate
    python3 -m pip install --upgrade pip
```
* Если у вас windows
```bash
    python -m venv env
    source env/scripts/activate
    python -m pip install --upgrade pip
```

### 3. Установить зависимости из файла requirements.txt:
```bash
pip install -r requirements.txt
```

### 4. Выполнить миграции:
* Если у вас Linux/macOS
```bash
    python3 manage.py migrate
```
* Если у вас windows
```bash
    python manage.py migrate
```
Запустить проект:
* Если у вас Linux/macOS
```bash
    python3 manage.py runserver
```
* Если у вас windows
```bash
    python manage.py runserver
```
### 5. Наполнение базы данных данными:
Фикстуры проекта лежат в папке /data
* Для наполнения БД данными нужно выполните команду:
```bash
python manage.py load_data
```

### 6. Запуск сервера
```bash
python manage.py runserver
```
Сервер будет доступен по адресу: http://127.0.0.1:8000/

### Запуск тестов.
```bash
pytest
```

### Документация API
Документация доступна после запуска сервера:
Swagger UI: http://127.0.0.1:8000/swagger/
