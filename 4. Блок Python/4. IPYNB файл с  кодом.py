import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Прочитайте данные (переменную назовите 'df')
df = pd.read_csv('C:/Users/Кайрат/Desktop/Информация с Караван/ДЗ Аналитика данных/Python_ akademica/academica/Final project/data.csv')

# Вывести несколько первых строк таблицы данных
#print(df.head())

#  1. Проверяем формат столбцов
#print(df.info())

#  2. Сразу переведем столбец "Дата" в правильный формат

df['Дата'] = pd.to_datetime(df['Дата'])
#print(df.info())

#  3. Сгруппируйте данные по дате, посчитайте количество продаж


grouped_df = df.groupby('Дата').sum('Количество')
#print(grouped_df)

#  4. Вывести несколько первых строк сгруппированных данных

#print(df.head(10))

#  5. Нарисуйте график продаж у `grouped_df`

plt.figure(figsize=(12, 5))
plt.plot(df['Дата'], df['Количество'])
plt.xlabel('Дата')
plt.ylabel('Количество')
plt.title('График продаж')
plt.grid()
plt.show()

#  6. Опишите что вы видите на графике. Ваша задача - максимально описать график
# C января по май месяц количество продаж изменяется в пределах от 18 до 50 ед.
# В 28 июня зафиксирована максимальное количество продаж 200 ед.
# С июля по сентябрь сколичество продаж увеличилась по сравнению с первой половиной года,
# который изменяется в пределах от 20 до 50 ед. Максимальное количество продаж зафиксирована 
# 29 и 31 июля сщщтвественно 80 и 140 ед.

'''#  7. Найдите строку, у которой максимальный выброс по количеству продаж (нужно найти выброс у `df`)

df_max = df['Количество'].max() 
df_max_row = df[df['Количество'] == df_max]
print(f'Максимальный выброс по количеству продаж: {df_max_row}')

#  8. Найдите топовый товар по продажам по средам за июнь, июль, август у 3 склада

df_1 = df[df['Склад'] == 3]

#  Фильтрация по месяцам и по средам

df_month = df_1[df_1['Дата'].dt.month.isin([6, 7, 8])]
#print(f'Количество по средам недели: {df_month}')

df_week = df_month[df_month['Дата'].dt.weekday == 2]
#print(f'Количество по средам недели: {df_week}')

df_top =df_week.groupby('Номенклатура')['Количество'].sum()

top_product = df_top.idxmax()
top_value = df_top.max()
print(f'Количество по топ товарам {top_product}:  {top_value} ')


#Скачайте данные по погоде с https://rp5.ru/Архив_погоды_в_Астане (скачайте исходные данные, и далее преобразуйте так, 
# чтобы мы имели Дату и Среднюю температуру за день), объедините таблицу температуры
#  с `grouped_df`, и нарисуйте график `y=['Количество продаж', 'T']`, где Т это температура. А также отдельно график температуры.


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


df_1 = pd.read_csv('C:/Users/Кайрат/Desktop/Информация с Караван/ДЗ Аналитика данных/Python_ akademica/academica/Final project/погода_п.csv', sep=';')

#print(df_1.columns.tolist())

#print(df_1.head())

#print(df_1.info())
df_1["Дата"] = pd.to_datetime(df_1["Дата"], format="%d.%m.%Y %H:%M")

df_1.rename(columns={'T': 'Средняя температура'}, inplace=True)

df_1['Дата'] = df_1['Дата'].dt.floor('d')
temp_day = df_1.groupby('Дата')['Средняя температура'].mean().reset_index()

print(temp_day)
#print(df.info())



plt.figure(figsize=(12, 5))
plt.plot(df_1['Дата'], df_1['Средняя температура'])
plt.xlabel('Дата')
plt.ylabel('Средняя температура')
plt.title('График изменения температуры')
plt.grid()
plt.show()'''