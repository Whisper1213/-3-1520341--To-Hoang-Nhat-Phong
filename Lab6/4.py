import seaborn
import matplotlib.pyplot as plt
df = __import__('1').df
seaborn.set_theme(style='whitegrid')
plt.figure(figsize=(10, 5))
seaborn.histplot(data=df,x='conversion',hue='channel',kde=True,element='step')
plt.title('4.1')
plt.xlabel('Conversion')
plt.ylabel('Количество наблюдений')
plt.tight_layout()
plt.show()


plt.figure(figsize=(10, 6))
seaborn.boxplot(data=df,x='region', y='revenue',hue='channel',palette='pastel')
plt.title('4.2')
plt.xlabel('Регион')
plt.ylabel('Выручка')
plt.legend(title='Канал (channel)', loc='upper left')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))
seaborn.violinplot(data=df,x='region',y='conversion',hue='region')
plt.title('4.3')
plt.xlabel('Регион')
plt.ylabel('Conversion')
plt.tight_layout()
plt.show()