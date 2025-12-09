import datetime
import os
import requests
import logging
from dotenv import load_dotenv

from src.config import BASE_URL

load_dotenv()
API_KEY=os.getenv('API_KEY')


logger = logging.getLogger('news')
file_handler = logging.FileHandler('logs/news.log', encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s %(name)s %(levelname)s: %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.INFO)

def new_get(query: str, exception_words: list, api_key: str=API_KEY)-> list:
    today = datetime.datetime.today()
    params = {
        'q': query,
        #'from' : today.strftime('%Y-%m-%d'),
        'sortBy':'publishedAt',
        'apiKey': api_key,
    }
    try:
        logger.info(f"Выполняем запрос со словами: {query}")
        response = requests.get(
            url=BASE_URL,
            params=params,
        )
        new_data = response.json()
        if new_data.get('status') != 'ok':
            logger.info("Статей не нашлось")
            return []
        articles_list = new_data.get('articles',[])
        result_articles = []
        logger.info(f"Выводим слова которые необходимо исключить(через запятую): {', '.join(exception_words)}")
        for article in articles_list:
            content = f'{article.get("title")} {article.get("content")}'.lower()
            if any(word.lower() in content for word in exception_words):
                continue # Строчки 32 и 33 одно и то же что истроки 34-39 Важно!
            # exception_flag = False
            # for word in exception_words:
            #     if word in content:
            #         exception_flag = True
            # if exception_flag:
            #     continue
            result_articles.append({
                'title': article.get('title'),
                'author': article.get('author'),
                'description': article.get('content'),
                'url' : article.get('url'),
            })
        return result_articles
    except requests.RequestException as ex:
        logger.error(f"Произошла ошибка: {ex}")
        return []
    except Exception as ex:
        logger.error(f"Произошла ошибка: {ex}")
        return []
