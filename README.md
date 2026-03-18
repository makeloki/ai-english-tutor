# 🇬🇧 AI English Tutor Bot

Телеграм-бот на базе ИИ для изучения английского языка. Проект упакован в Docker-контейнер для удобного развертывания.

## 🚀 Основные функции
* **Интеллектуальный диалог:** Общение с моделью GigaChat (Sber).
* **Работа над ошибками:** Бот автоматически исправляет грамматику и объясняет правила на русском.
* **Контекстное обучение:** Помощь в подборе слов и фраз в реальном времени.

## 🛠 Стек технологий
* **Language:** Python 3.12
* **Framework:** aiogram 3.x
* **AI Engine:** GigaChat API
* **Infrastructure:** Docker, Docker Compose, Linux

## 📦 Запуск через Docker (Рекомендуется)

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/ТВОЙ_НИК/ai-english-tutor.git
   cd ai-english-tutor
   ```

2. **Создайте файл .env** и добавьте туда свои ключи (см. пример выше).

3. **Запустите проект одной командой:**
   ```bash
   sudo docker-compose up --build -d
   ```

## 🛠 Ручной запуск (venv)
Если вы хотите запустить бота без Docker:
1. `python3 -m venv venv && source venv/bin/activate`
2. `pip install -r requirements.txt`
3. `python3 bot.py`

---
*Developed by Maxim as a DevOps Portfolio Project.*
