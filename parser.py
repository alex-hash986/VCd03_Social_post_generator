import requests
from bs4 import BeautifulSoup

def get_site_content(url: str) -> str:
    """Загружает страницу и извлекает чистый текст"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # 1. Загрузка страницы
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # 2. Очистка HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Удаляем мусорные теги
        for tag in soup(['script', 'style', 'header', 'footer', 'nav', 'aside']):
            tag.decompose()
            
        # 3. Извлечение и форматирование текста
        text = soup.get_text(separator=' ')
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        clean_text = ' '.join(lines)
        
        # Ограничиваем объем (для экономии токенов)
        return clean_text[:6000]
        
    except Exception as e:
        return f"Ошибка парсинга: {e}"

if __name__ == "__main__":
    url = "https://example.com"
    print(f"Проверка парсера для: {url}")
    print(get_site_content(url))
