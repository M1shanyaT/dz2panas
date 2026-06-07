import pandas as pd

# Задание 1
# Напишите функцию, которая классифицирует фильмы из материалов занятия по правилам:
# оценка 2 и ниже — низкий рейтинг;
# оценка 4 и ниже — средний рейтинг;
# оценка 4.5 и 5 — высокий рейтинг.
# Результат классификации запишите в столбец class.

movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')
merge_mt = pd.merge(movies, ratings, on='movieId').groupby('title')['rating'].mean().to_frame(name='mean_rating')

def class_rating(row):
  if row <= 2:
    return 'низкий рейтинг'
  elif row > 2 and row <= 4:
    return 'средний рейтинг'
  else:  
    return 'высокий рейтинг'
  
merge_mt['class'] = merge_mt['mean_rating'].apply(class_rating)
  
print(merge_mt.head())

# Задание 2
# Используйте файл keywords.csv.
# Нужно написать гео-классификатор, который каждой строке сможет выставить 
# географическую принадлежность определённому региону. 
# Т. е. если поисковый запрос содержит название города региона, 
# то в столбце ‘region’ пишется название этого региона. 
# Если поисковый запрос не содержит названия города, то ставим ‘undefined’.  

keywords = pd.read_csv('keywords.csv')

def geo_class(word):
   kw = str(word).lower()
   if 'москва' in kw or 'тула' in kw or 'ярославль' in kw:
     return 'Центр'
   elif 'петербург' in kw or 'псков' in kw or 'мурманск' in kw:
     return 'Северо-Запад'
   elif 'владивосток' in kw or 'сахалин' in kw or 'хабаровск' in kw:
     return 'Дальний Восток'
   else:
     return 'undefined'
   
keywords['region'] = keywords['keyword'].apply(geo_class)

print(keywords.head())
