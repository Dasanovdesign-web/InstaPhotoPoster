import google.generativeai as genai
import os
from dotenv import load_dotenv

# 1. Загружаем переменные из .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Ошибка: API ключ не найден в .env! Проверь файл.")
    exit()

# 2. Настраиваем конфигурацию через переменную
genai.configure(api_key=api_key)

print("--- Доступные модели Gemini ---")
try:
    for model in genai.list_models():
        # Мы ищем те, которые поддерживают генерацию контента
        if 'generateContent' in model.supported_generation_methods:
            print(f"Имя: {model.name}")
            print("-" * 20)
except Exception as e:
    print(f"Ошибка при обращении к API: {e}")