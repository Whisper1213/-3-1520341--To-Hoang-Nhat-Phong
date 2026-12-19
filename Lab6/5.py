import plotly.express as px

df = __import__('1').df
df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()
bd = df.groupby(['month', 'channel'], as_index=False)['revenue'].sum()

z1 = px.line(bd, x='month', y='revenue', color='channel',title='6.1')
z1.show()

z2 = px.scatter(df, x='conversion',y='revenue',size='users',color='region',title='6.2')
z2.show()
df['week'] = df['date'].dt.to_period('W').astype(str)
bd1 = df.sort_values('week')

z3 = px.scatter(bd1, x='users', y='revenue', color='region',animation_frame='week',title='6.3',range_x=[0, 1001], range_y=[0, 15001])
z3.update_layout(showlegend=False)
z3.show()
z1.write_html('5.html', include_plotlyjs=True)