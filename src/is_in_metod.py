import pandas as pd

reviews = pd.read_csv('../news/winemag-data-130k-v2.csv')
italy_france_reviews = reviews.loc[reviews.country.isin(['Italy', 'France'])]
print(italy_france_reviews)
print(25 * '\\\\')
not_null_price_reviews = reviews.loc[reviews.price.notnull()==False]
print(not_null_price_reviews)



data_s = {
    'student_id': ['001', '002', '003'],
    'name': ['Alice', 'Bob', 'Charlie'],
    'grade': [87, 92, 78]
}
print(data_s)

reviews_1 = pd.DataFrame(data_s)
# Присвоить значение 'everyone' всем значениям в столбце `critic`
reviews_1['grade'] = 'everyone'

# Создание нового столбца с обратным порядком индексов
reviews_1['index_backwards'] = range(len(reviews_1), 0, -1)

print(reviews_1)
