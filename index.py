import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

movies_data = pd.read_csv('imdb_top_1000.csv')
print(movies_data.columns)
top10 = movies_data.sort_values(by='IMDB_Rating', ascending=False).head(10)
print(top10[['Series_Title', 'IMDB_Rating']])

plt.figure(figsize=(10,6))
sns.barplot(x='Series_Title', y='IMDB_Rating', data=top10, color='red')
plt.ylim(8, 10)
plt.xlabel('Title')
plt.ylabel('IMDB rating')
plt.grid(True, linestyle='--', alpha=0.5)
plt.title('Top 10 Movies by IMDB Rating')
plt.xticks(rotation=45, ha='right')
plt.show()
