import re

text = "The price of the product is $100.50, €200.75 and £300.99"

result = re.findall(r'[$€£]\d+\.\d+', text)

print(result)


# Компиляция регулярного выражения
pattern = re.compile(r'\d+')

# Замена всех чисел на слово 'number'
text = 'I have 2 apples and 5 bananas'
# В Python иногда функции или методы могут возвращать сразу несколько значений, которые обычно оформляются в виде кортежа.
# В данном случае метод pattern.subn('number', text) возвращает кортеж из двух элементов.
# new_text: Это первый элемент кортежа, который содержит новую строку, где все числовые вхождения были заменены на слово 'number'.
#num_subs: Это второй элемент кортежа, который содержит число замен, произведённых в строке.
# В данном примере это число равно 2, так как в строке "I have 2 apples and 5 bananas" было заменено два числа (2 и 5) на слово "number".
new_text, num_subs = pattern.subn('number', text)
print(new_text)
print(num_subs)

patterns = [
    re.compile(r'(\d{2})/(\d{2})/(\d{4})'), # Формат DD/MM/YYYY
    re.compile(r'(\d{2})-(\d{2})-(\d{4})'), # Формат MM-DD-YYYY
    re.compile(r'(\d{4})\.(\d{2})\.(\d{2})') # Формат YYYY.MM.DD
]

def normalize_date(date_str):
    for pattern in patterns:
        match = pattern.search(date_str)
        #print(pattern)
        if match:  # Убедимся, что нашли совпадение
            #print(match) # Выводим на печать match чтоб  ыидеть что это генератор из него мы спомощью метода .grup можем выбрать числа-даты
            print(match.groups())  # Выводим метод grups() чтоб увидеть верно ли мы обратились к методу-проверка
            if pattern.pattern == r'(\d{2})/(\d{2})/(\d{4})':  # Формат DD/MM/YYYY to YYYY-MM-DD
                return f'{match.group(3)}-{match.group(2)}-{match.group(1)}'
            elif pattern.pattern == r'(\d{2})-(\d{2})-(\d{4})': # Формат MM-DD-YYYY to YYYY-MM-DD
                return f'{match.group(3)}-{match.group(1)}-{match.group(2)}'
            elif pattern.pattern == r'(\d{4})\.(\d{2})\.(\d{2})':  # Формат YYYY.MM.DD to YYYY-MM-DD
                return f'{match.group(1)}-{match.group(2)}-{match.group(3)}'
    return None

def extract_and_normalize_dates(strings):
    normalized_dates = []
    for string in strings:
        normalized_date = normalize_date(string)
        if normalized_date:
            normalized_dates.append(normalized_date)
    return normalized_dates



dates = [
    "Сегодня 23/04/2021",
    "Встреча назначена на 12-05-2020",
    "Событие произошло 2019.06.17",
    "Дата: 15/08/2022, запомни ее!",
    "Запланировано на 07-31-2023"
]
normalized_data = extract_and_normalize_dates(dates)
print(normalized_data)

# Компиляция регулярного выражения
pattern_1 = re.compile(r'\d+')

# Строка для замены
text = 'I have 2 apples and 5 bananas'

# Замена всех чисел на слово 'number', но максимум 1 замена
new_text = pattern_1.sub('number', text, count=2)
print(new_text)


# text_1 = "ab cd abcd"
# matches = re.findall(r'ab|cd', text_1)
# print(matches)


email_adres = '''
K-natali_2009@gmail.com.eu
CksdljdUO123-58@gmail.com
k-fanGY580_2@mail.ru
orey3210_2@my-work.net
I have 2 apples and 5 bananas
555-11-25
'''
pattern_2 = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
#pattern_2 = re.compile(r"\b[\w\.-]+@[\w\.-]+\.\w+\b") # или можно так вместо 89 строки 90

matches_1 = pattern_2.finditer(email_adres)
# print(type(matches_1))
# print(type(email_adres))
for match in matches_1:
    print(match)



email_adres_1 = ['K-natali_20_20@gmail.com.eu','CksdljdUO123-58@gmail.com','k-fanGY580_2@mail.ru','orey3210_2@my-work.net','I have 2 apples and 5 bananas','8(905)555-11-25']

gmail_com = []
for email in email_adres_1:
    if re.search(r'\b\w+@gmail\.com$', email):
        gmail_com.append(email)
print(gmail_com)



text = '''
Visit my website at https://www.example.com
or you can check out https://www.someotherexample.com
'''

pattern_3 = re.compile(r'(https{1}):\//.*')
# или можно так:
# pattern = re.compile(r'https?://(www\.)?(\w+)(\.\w+)')
match_3 = pattern_3.finditer(text)

urls = [matches.group() for matches in match_3]
print(urls)


text_call = '''
Позвоните мне по номеру 555-123-4567 или 555-987-6543
'''

pattern_4 = re.compile(r'(\d{3}-\d{3}-\d{3})')
match_4 = pattern_4.finditer(text_call)
namber_fone = [match_namber.group() for match_namber in match_4 ]
print(namber_fone)


text_blue = 'Цвет неба - синий.'

blue_str = re.sub('синий', 'blue', text_blue)
print(blue_str)