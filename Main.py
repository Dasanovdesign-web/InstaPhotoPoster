import sys
import os
import io
import threading
from PIL import Image
import customtkinter as ctk
from google import genai 
from google.genai import types
from dotenv import load_dotenv

# 1. Загружаем окружение ПЕРЕД инициализацией чего-либо еще
load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

# 2. Проверка ключа 
if not GEMINI_KEY:
    print("Ошибка: Переменная GEMINI_API_KEY не найдена. Проверь файл .env!")
    sys.exit(1)

# 3. Фикс кодировки для Windows
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 4. Инициализация клиента
client = genai.Client(api_key=GEMINI_KEY)

class InstaApp(ctk.CTk):
    def __init__(self, image_path):
        super().__init__()

        if not os.path.exists(image_path):
            print(f"Ошибка: файл не найден: {image_path}")
            sys.exit(1)

        self.image_path = image_path
        self.title("Instagram AI Publisher | Senior Edition")
        self.geometry("600x900")
        ctk.set_appearance_mode("dark")

        self.setup_ui()
        self.load_preview()

    def setup_ui(self):
        self.label_img = ctk.CTkLabel(self, text="")
        self.label_img.pack(pady=10)

        ctk.CTkLabel(self, text="Пост (AI Copywriter):").pack()
        self.desc_text = ctk.CTkTextbox(self, width=540, height=250)
        self.desc_text.pack(pady=5)

        ctk.CTkLabel(self, text="Хештеги:").pack()
        self.tags_text = ctk.CTkTextbox(self, width=540, height=80)
        self.tags_text.pack(pady=5)

        self.btn = ctk.CTkButton(
            self,
            text="Сгенерировать",
            command=self.start_ai_thread
        )
        self.btn.pack(pady=10)

        self.status = ctk.CTkLabel(self, text="Ожидание...", text_color="cyan")
        self.status.pack()

    def load_preview(self):
        img = Image.open(self.image_path)
        w, h = img.size
        ratio = 320 / max(w, h)
        self.preview = ctk.CTkImage(
            light_image=img,
            size=(int(w * ratio), int(h * ratio))
        )
        self.label_img.configure(image=self.preview)

    def start_ai_thread(self):
        self.btn.configure(state="disabled")
        self.status.configure(text="Генерация...", text_color="cyan")
        threading.Thread(target=self.run_ai, daemon=True).start()

    def run_ai(self):
        try:
                    
            with open(self.image_path, "rb") as f:
                img_data = f.read()

            prompt = (
                "Проанализируй фото и напиши пост для Instagram на русском языке. "
                "Стиль: вовлекающий и профессиональный. "
                "В конце добавь хештеги. "
                "Раздели текст и хештеги строкой '==='."
            )
            
            response = client.models.generate_content(
                model="gemini-2.0-flash", 
                contents=[
                    prompt,
                    types.Part.from_bytes(data=img_data, mime_type="image/jpeg")
                ]
            )

            self.after(0, self.update_ui_success, response.text)

        except Exception as e:
            self.after(0, self.update_ui_error, str(e))

    def update_ui_success(self, full_text):
        self.desc_text.delete("0.0", "end")
        self.tags_text.delete("0.0", "end")
        
        if "===" in full_text:
            desc, tags = full_text.split("===", 1)
            self.desc_text.insert("0.0", desc.strip())
            self.tags_text.insert("0.0", tags.strip())
        else:
            self.desc_text.insert("0.0", full_text.strip())
        
        self.status.configure(text="Готово!", text_color="green")
        self.btn.configure(state="normal")

    def update_ui_error(self, err_msg):
        print("ERROR:", err_msg)
        self.desc_text.delete("0.0", "end")
        self.desc_text.insert("0.0", f"ОШИБКА:\n{err_msg}")
        self.status.configure(text="Ошибка", text_color="red")
        self.btn.configure(state="normal")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        app = InstaApp(sys.argv[1])
        app.mainloop()
    else:
        print("Использование: python main.py image.jpg")