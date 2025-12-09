import re
from collections import Counter, defaultdict, deque

import random
import string
'''
№ 2 Программа, которая извлекает все хештеги из заданного текста.
'''

text = 'Я сгедня сделал #Python, завтра я буду изучать #MachineLearning, а вчера я изучал #DataScience.'
pattern = r'#\w+\b'

heshtegs = re.findall(pattern,text)

print(heshtegs)


'''
№ 3 Программа, которая проверяет строки на соответствие требованиям пароля: длина не менее 8 символов, 
наличие хотя бы одной большой буквы, одной маленькой буквы и одной цифры.
'''
str_parol = ['Misha120', 'Masha20', 'antonina18', 'Macron', 'alicE980', 'sveta']

pattern_p = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d]{8,}$'

control_parol = [parol for parol in str_parol if re.match(pattern_p,parol)]

print(control_parol)


'''
№ 4 Программа, которая подсчитывает, сколько раз каждое слово встречается в тексте. Используйте 
collections.Counter.
'''

words_= 'banana, apple, banana, orange, apple, Alice, apple, Alice, Bob'
words_list = words_.split(', ')
words_count = Counter(words_list)
print(words_count)

'''
Используйте defaultdict, чтобы создать словарь, где значения по умолчанию будут равны пустым спискам. Затем добавьте несколько ключей и значений в этот словарь.
'''

dict_list = defaultdict(list)

list_t = [('группа1','элемент1'), ('группа2','элемент2'), ('группа3','элемент3'),('группа4','элемент4')]

for key, val in list_t:
    dict_list[key].append(val)
print(dict_list)

number_list = deque([1,2,3])

number_list.append(4)
number_list.append(5)
number_list.append(6)
number_list.appendleft(0)

while number_list:
    print(number_list.popleft())


'''
Программа, которая создает случайный пароль длиной 12 символов, в котором используются буквы верхнего и нижнего регистра, цифры и специальные символы.
'''

all_symbols = string.ascii_letters + string.digits + string.punctuation

password = ''.join(random.choice(all_symbols)for _ in range(12))

print(password)