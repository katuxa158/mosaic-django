### Mosaic

Реализация веб-приложения для публикации изображений

### Инструкция по запуску приложения

### 1. Создание виртуального окружения

```bash
python -m venv .venv
.venv\Scripts\activate  
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Создание миграций

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Создание директорий для медиа

```bash
mkdir -p media/profile_images
mkdir -p media/post_images
```

### 5. Запуск сервера

```bash
python manage.py runserver
```

Приложение будет доступно по адресу: **http://127.0.0.1:8000/**