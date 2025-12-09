from collections import Counter, defaultdict, deque, namedtuple

# Создаем список
my_list = ['apple', 'banana', 'apple', 'orange', 'banana', 'banana']
# Создаем объект Counter на основе списка
counted = Counter(my_list)
# Выводим результаты подсчета
print(counted)


# Создаем defaultdict, который возвращает 0 для отсутствующих ключей
my_dict = defaultdict(int)
# Добавляем значение
my_dict['one'] = 1

# Выводим существующее значение
print(my_dict['one'])


# Выводим значение для отсутствующего ключа
print(my_dict['two'])

def get_top_words(my_list, top=3):
    counter_words = Counter(my_list)
    return counter_words.most_common(top)



def grades_group(grades_list):
    name_dict = defaultdict(list)
    for name, grade in grades_list:
        name_dict[name].append(grade)

    return name_dict


# Создание deque
my_deque = deque([1, 2, 3])
# Добавление элемента в начало очереди
my_deque.appendleft(0)
# Добавление элемента в конец очереди
my_deque.append(4)
# Удаление элемента из начала очереди
my_deque.popleft()
# Удаление элемента из конца очереди
my_deque.pop()
# Вывод очереди


# Отрицательное n — если n отрицательное, элементы сдвигаются влево. Например, если deque содержит [a, b, c, d, e] и мы
# применяем rotate(-2), результат будет [c, d, e, a, b]. Это происходит так: первые два элемента [a, b]перемещаются в конец, а остальные сдвигаются влево.
my_deque_a = deque(["a","b","c","d","e"])
# my_deque_a.rotate(-2)
my_deque_a.rotate(3)


# Создание класса Point
Point = namedtuple('Point', ['x', 'y', 'a', 'b'])
# Создание объекта Point
p = Point(1, 2, 3, 4)

# Метод namedtuple - это фабрика для создания именованных кортежей.
# Методы namedtuple:
# _replace(**kwargs) — возвращает новый объект с замененными полями.
# _asdict() — возвращает OrderedDict, представляющий кортеж.
# _fields — возвращает список с именами полей.
# _make(iterable) — создает namedtupleиз итерируемого объекта.

#Создает новый объект с замененными полями. Вывод print(p2) строка 83
p2=p._replace(a=100)
# Создание итерируемого объекта. Вывод print(p3) строка 90
p3 = Point._make([3,150,-1,25])

if __name__ == '__main__':
    print(get_top_words(['apple', 'banana', 'apple', 'orange', 'banana', 'banana']))

    grades = [("Alice", 85), ("Alice", 95), ("Bob", 85), ("Bob", 75), ("Alice", 88)]
    print(grades_group(grades))
    print(my_deque)
    print(my_deque_a)
    # Вывод значений объекта Point, т.е p=Point(1, 2, 3, 4)
    print(p.x, p.y, p.b)
    print(p2)
    #Преобразование в словарь
    print(p2._asdict())
    print(p._asdict())
    # Возвращает список с именами полей, т.е ключами, т.к. у кортежа p и p2 ключи/имена полей одинаковы, то вывод идентичен.
    print(p._fields)
    print(p2._fields)
    print(p3)




