import pandas as pd

# 1. Carregar os dados
train = pd.read_csv('data/train.csv')

# 2. Contar a quantidade exata de cada Target
print("📊 CONTAGEM DE DADOS (TARGET):")
contagem = train['Target'].value_counts()
print(contagem)

print("\n📊 PORCENTAGEM (%):")
# O normalize=True transforma em porcentagem
porcentagem = train['Target'].value_counts(normalize=True) * 100
print(porcentagem)
