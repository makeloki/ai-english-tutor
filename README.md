# 🇬🇧 AI English Tutor Bot

Телеграм-бот на базе ИИ для изучения английского языка. Проект создан в рамках исследования «Влияние ИИ на изучение языков».

## 🚀 Основные функции
* **Интеллектуальный диалог:** Общение с моделью GigaChat (Sber).
* **Работа над ошибками:** Бот автоматически исправляет грамматику и объясняет правила на русском.
* **Контекстное обучение:** Помощь в подборе слов и фраз в реальном времени.

## 🛠 Стек технологий
* **Language:** Python 3.12
* **Framework:** aiogram 3.x (асинхронная работа)
* **AI Engine:** GigaChat API
* **Infrastructure:** Linux (Ubuntu), python-dotenv, Git

## 📦 Установка и запуск

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/ТВОЙ_НИК/ai-english-tutor.git
   cd ai-english-tutor
   ```

2. **Настройте окружение:**
   Создайте файл `.env` и добавьте туда свои ключи:
   ```env
   TELEGRAM_TOKEN=ваш_токен
   GIGACHAT_CREDENTIALS=ваш_ключ
   ```

3. **Запустите через venv:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python3 bot.py
   ```

---
*Developed by Maxim as a DevOps Portfolio Project.*
