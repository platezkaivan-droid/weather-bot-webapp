# 🚀 Настройка GitHub репозитория для Web App

## 📋 Шаги для создания репозитория:

### 1. Создайте репозиторий на GitHub
1. Перейдите на https://github.com/new
2. **Repository name**: `weather-bot-webapp`
3. **Description**: `🌍 Web App для интерактивной карты погоды Telegram бота`
4. Выберите **Public**
5. **НЕ** добавляйте README, .gitignore или лицензию (у нас уже есть файлы)
6. Нажмите **Create repository**

### 2. После создания репозитория выполните:
```bash
# Мы уже в папке weather-bot-webapp и файлы готовы
git push -u origin main
```

### 3. Настройте GitHub Pages
1. Перейдите в **Settings** вашего репозитория
2. Найдите раздел **Pages** в левом меню
3. В разделе **Source** выберите:
   - **Deploy from a branch**
   - **Branch**: `main`
   - **Folder**: `/ (root)`
4. Нажмите **Save**

### 4. Проверьте Web App
После настройки GitHub Pages (может занять несколько минут):
- **Главная страница**: https://platezkaivan-droid.github.io/weather-bot-webapp/
- **Web App**: https://platezkaivan-droid.github.io/weather-bot-webapp/weather_map.html

### 5. Обновите URL в боте
В файле `weatherbot/keyboards.py` URL уже настроен правильно:
```python
web_app_url = "https://platezkaivan-droid.github.io/weather-bot-webapp/weather_map.html"
```

## ✅ Готово!
После выполнения всех шагов Web App будет работать в Telegram боте.

## 🔧 Локальное тестирование
Для тестирования Web App локально:
```bash
# В папке weather-bot-webapp
python -m http.server 8000

# Откройте в браузере:
# http://localhost:8000/weather_map.html
```