import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Загружаем переменные из .env 
load_dotenv()

class LLMClient:
    def __init__(self, model="gpt-4o-mini"):
        # Авторизация через заголовки (Bearer token) [cite: 43]
        self.client = OpenAI(
            api_key=os.getenv("API_KEY"),
            base_url=os.getenv("BASE_URL")
        )
        self.model = model

    def chat(self, user_prompt: str) -> str:
        """Простой запрос, возвращает текст [cite: 44]"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": user_prompt}]
        )
        return response.choices[0].message.content

    def chat_with_system(self, system_prompt: str, user_prompt: str) -> str:
        """Отправка с системным промптом [cite: 45]"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        return response.choices[0].message.content

    def chat_json(self, system_prompt: str, user_prompt: str) -> dict:
        """Запрос со структурированным ответом в формате JSON """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt + " Ответь строго в формате JSON."},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)

# Точка входа для тестового запуска 
if __name__ == "__main__":
    client = LLMClient()
    print("Проверка связи...")
    try:
        test_reply = client.chat("Привет! Если ты меня слышишь, ответь 'OK'.")
        print(f"Ответ нейросети: {test_reply}")
    except Exception as e:
        print(f"Ошибка подключения: {e}")
