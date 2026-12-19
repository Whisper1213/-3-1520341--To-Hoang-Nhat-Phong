import matplotlib.pyplot as plt

df = __import__('1').df
df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()
bd = df.groupby('month')[['revenue', 'users']].sum().sort_index()
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['axes.unicode_minus'] = False
gr, xy1 = plt.subplots(figsize=(12, 6))
xy1.plot(bd.index, bd['revenue'],linewidth=2,color='blue')
xy1.set_xlabel('Месяц')
xy1.set_ylabel('Выручка (руб.)', color='blue')

xy2 = xy1.twinx()
xy2.plot(bd.index, bd['users'], color='red', label='Пользователи (users)')
xy2.set_ylabel('Пользователи (чел.)', color='red')
xy2.grid(False)

xy1.annotate(
    f'Макс. выручка: {bd['revenue'].max():.2f}',
    xy=(bd['revenue'].idxmax(), bd['revenue'].max()),
    xytext=(bd['revenue'].idxmax(), bd['revenue'].max() * 1.01),
    arrowprops=dict(facecolor='black', arrowstyle='->'),
)
plt.tight_layout()
gr.savefig('3_chart.png', dpi=150)
gr.savefig('3_chart.svg', dpi=150)
plt.show()