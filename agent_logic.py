from app.services.llm_client import LLMClient
from app.services.parser import get_site_content

class SocialAgent:
    def __init__(self):
        self.llm = LLMClient()

    def generate_post(self, url: str, style: str = "ироничный") -> str:
        # 1. Получаем контент с сайта
        print(f"Анализирую сайт: {url}...")
        content = get_site_content(url)
        
        if "Ошибка парсинга" in content:
            return content

        # 2. Формируем системный промпт (согласно варианту 8)
        system_prompt = f"Ты эксперт по написанию постов для соцсетей. Твой стиль: {style}."
        
        user_prompt = f"""
        На основе следующего контента с сайта напиши короткий и вовлекающий пост (до 800 символов).
        Используй эмодзи, структурируй текст.
        
        Контент сайта:
        {content}
        """

        # 3. Запрос к нейросети
        print("Генерирую пост...")
        post = self.llm.chat_with_system(system_prompt, user_prompt)
        
        return post

if __name__ == "__main__":
    agent = SocialAgent()
    print("\n--- ТЕСТОВЫЙ ЗАПУСК АГЕНТА ---")
    # Тестируем на простом примере
    result = agent.generate_post("https://example.com")
    print("\nФИНАЛЬНЫЙ РЕЗУЛЬТАТ:")
    print(result)
