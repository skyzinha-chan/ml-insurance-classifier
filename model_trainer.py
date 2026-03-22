import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

# 1. Carregar os dados
train = pd.read_csv('data/train.csv')
test = pd.read_csv('data/test.csv')

# 2. Pré-processamento simples
categorical_cols = ['Distributor', 'Product', 'Destination', 'Gender']  

# Preencher valores nulos caso existam
train = train.ffill()
test = test.ffill()

le = LabelEncoder()

# Aplicar Label Encoding nas colunas de texto
for col in categorical_cols:
    full_data = pd.concat([train[col], test[col]], axis=0).astype(str)
    le.fit(full_data)
    train[col] = le.transform(train[col].astype(str))
    test[col] = le.transform(test[col].astype(str))

# 3. Separar features e target
X = train.drop(columns=['ID', 'Target'])
y = train['Target']

# 4. Dividir os dados em treino e validação
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Treinar o modelo
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. Avaliar o modelo
val_preds = model.predict(X_val)
score = f1_score(y_val, val_preds, average='weighted')
print(f"F1 Score na Validação: {score * 100:.2f}")

# 7. Fazer previsões no conjunto de teste
test_features = test.drop(columns=['ID'])
final_predictions = model.predict(test_features)

# 8. Criar o arquivo de submissão
submission = pd.DataFrame({
    'ID': test['ID'],
    'Target': final_predictions
})

# Salvar o CSV final
submission.to_csv('data/submission.csv', index=False)
print("Arquivo submission.csv criado com sucesso!")