import json

import requests
import logging


logging.basicConfig(
    filename='logs/task_1.log',
    filemode='a+',
    format='%(levelname)s:%(name)s:Request time:%(asctime)s',
    level=logging.INFO
)

logger = logging.getLogger('get_users_api')
URL = 'https://jsonplaceholder.typicode.com/users'

def get_users_api():
    """
    Получение файла из какого-то URL, далее открытие и запись-перезапись в файл
    """
    get_user = requests.get(URL)
    logger.info("Открытый файл, записываем в JSON-файл")
    with open('news/task_1.json', 'w') as f:
        json.dump(get_user.json(), f, indent=4)


