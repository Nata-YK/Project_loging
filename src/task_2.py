from itertools import dropwhile

import pandas as pd
print(pd.__version__)

#DataFrame
df = pd.DataFrame({'Yes': [50, 21], 'No': [131, 2]})
print(df)

df_1 = pd.DataFrame({
    'Bob': ['Мне это понравилось.', 'Это было ужасно.'],
    'Sue': ['Довольно хорошо.', 'Без вкуса.']
})
print(df_1)

#Series
print(25 * "*")
s = pd.Series([30, 35, 40], index=['Продажи 2015 года', 'Продажи 2016 года', 'Продажи 2017 года'], name='Товар A')
print(s)

print(25 * "*")
wine_reviews = pd.read_csv("../news/winemag-data-130k-v2.csv")
print(wine_reviews.shape)
print(wine_reviews.head(9))

print(25 * "*-*")
reviews = pd.read_csv("../news/winemag-data-130k-v2.csv", index_col=0)
print(reviews['country'][0])
print(25 * "*-*")
print(f'Чтобы выбрать строки, где значение в столбце points больше или равно 90, запишем:')
italy_reviews = reviews.loc[reviews.points >= 90]
print(italy_reviews['country'][:])
print(25 * "///**")
#Чтобы выбрать строки, где значение в столбце country равно "Italy" и значение в столбце points больше или равно 90, используйте оператор &:
high_rating_italy_reviews = reviews.loc[(reviews.country == 'Portugal') & (reviews.points >= 90)]
print(high_rating_italy_reviews)
#Чтобы выбрать строки, где значение в столбце country равно "Italy" или значение в столбце points больше или равно 90, используйте оператор |:
italy_or_high_rating_reviews = reviews.loc[(reviews.country == 'Italy') | (reviews.points >= 90)]
print(italy_or_high_rating_reviews)
print(25 * "--*")

data_s = {
    'student_id': ['001', '002', '003'],
    'name': ['Alice', 'Bob', 'Charlie'],
    'grade': [87, 92, 78]
}
print(data_s)
df_student = pd.DataFrame(data_s)
print(df_student)
# Установить 'student_id' в качестве индекса
df_student.set_index(['name'], drop=False,append=True,inplace=True)
print(5 * "--*")
# Легкий доступ к данным конкретного студента
print(df_student.loc[:])
print(df_student.loc[1])


