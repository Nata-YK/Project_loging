import datetime
import logging

from src.news_1 import new_get
from src.save_to_file import save_to_file
from src.task_1 import get_users_api

logger = logging.getLogger('main')
file_handler = logging.FileHandler('logs/main.log', encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s %(name)s %(levelname)s: %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.INFO)

def main():
    """ Главная функция для работы приложения"""
    try:
        logger.info(f"Запрос слов для поиска")
        query = input("Введите слова для поиска: ")
        exception_words = input("Введите слова которые необходимо исключить(через запятую): ").split(',')
        today = datetime.datetime.today()
        today_string = today.strftime('%Y-%m-%d')
        logger.info(f"Получение новостей по заданному слову {query}")
        articlse_list = new_get(query, exception_words)
        logger.info(f"Запись найденной информации в JSON-файл")
        file_name = f'{today_string}_{query.replace(" ", "_")}.json'
        file_path = f'news/{file_name}'
        save_to_file(articlse_list, file_path)
    except Exception as ex:
        logger.error(f"Произошла ошибка: {ex}")


if __name__ == '__main__':
    # main()
    get_users_api()