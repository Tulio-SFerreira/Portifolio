
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/vendas.csv')

print('Faturamento Total:', df['faturamento'].sum())

produto = df.groupby('produto')['faturamento'].sum()

produto.plot(kind='bar')

plt.title('Faturamento por Produto')
plt.tight_layout()
plt.show()
