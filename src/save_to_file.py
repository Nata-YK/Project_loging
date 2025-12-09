import json
import logging

logger = logging.getLogger('save_to_file')
file_handler = logging.FileHandler('logs/save_to_file.log', encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s %(name)s %(levelname)s: %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.INFO)


def save_to_file(data: list, file_path: str) -> None:
    """ Функция сохраняет файл по указанному пути """
    try:
        logger.info(f"Записываем файл по заданному пути {file_path}")
        with open(file_path, 'w', encoding='utf-8') as data_file:
            json.dump(data, data_file, ensure_ascii=False, indent=4)
    except Exception as ex:
        logger.error(f"Произошла ошибка: {ex}")

