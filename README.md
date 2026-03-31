 InstaPhotoPoster

Десктопное приложение на Python для автоматической генерации креативных постов и хештегов для Instagram. Использует мощь **Gemini 2.0 Flash** для анализа изображений.

 Возможности
- **AI-анализ фото:** Модель понимает, что на картинке, и пишет релевантный текст.
- **Copywriting:** Генерирует вовлекающий контент на русском языке.
- **Smart Hashtags:** Автоматически подбирает теги для охвата.
- **Modern UI:** Темная тема и адаптивный интерфейс на `customtkinter`.

Технологии
- **Python 3.11+**
- **Google GenAI SDK** (Gemini 2.0 Flash)
- **CustomTkinter** (GUI)
- **Pillow** (Image Processing)
- **python-dotenv** (Security)

 Как запустить
1. Клонируйте репозиторий.
2. Установите зависимости: `pip install -r requirements.txt`.
3. Создайте файл `.env` и добавьте свой `GEMINI_API_KEY`.
4. Запустите: `python Main.py path/to/your/image.jpg`.