import csv
# Функция DictReader  — позволяет читать CSV-файл и создавать СЛОВАРИ из строк файла.
# Ключами в словаре будут названия столбцов, а значениями — значения в соответствующих ячейках.

rows = [{'Name': 'Alice', 'Age': '25', 'Gender': 'Female'},
        {'Name': 'Bob', 'Age': '30', 'Gender': 'Male'},
        {'Name': 'Charlie', 'Age': '35', 'Gender': 'Male'}]

with open('file_DictWriter.csv', 'a', newline='') as file:
    fieldnames = ['Name', 'Age', 'Gender']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for row in rows:
        writer.writerow(row)


# Cоздания файла и записи данных(список) в него-первая строка это ключи
rows_1 = [['Name', 'Age', 'Gender'],
        ['Alice', '25', 'Female'],
        ['Bob', '30', 'Male'],
        ['Charlie', '35', 'Male']]

with open('file_writer.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(rows_1)
