import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

# 1. Carregar os dados
train = pd.read_csv('data/train.csv')
test = pd.read_csv('data/test.csv')

# 2. Pré-processamento simples
categorical_cols = ['Distributor', 'Product', 'Destination', 'Gender']
encoders = {}

# Preencher valores nulos caso existam
train = train.ffill()
test = test.ffill()



# Aplicar Label Encoding nas colunas de texto
for col in categorical_cols:
    le = LabelEncoder()
    
    train_values = train[col].astype(str).str.strip()
    test_values = test[col].astype(str).str.strip()

    full_data = pd.concat([train_values, test_values], axis=0)
    le.fit(full_data)

    train[col] = le.transform(train_values)
    test[col] = le.transform(test_values)

    encoders[col] = le  # Armazenar o encoder para uso futuro no app.py

# 3. Separar features e target
X = train.drop(columns=['ID', 'Target'])
y = train['Target']

# 4. Dividir os dados em treino e validação
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Treinar o modelo
model = RandomForestClassifier(
    n_estimators=100, random_state=42, class_weight='balanced')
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

# Salva o encoder e o modelo treinado
joblib.dump(model, 'modelo_seguro.joblib')
joblib.dump(encoders, 'encoders_seguro.joblib')

# Salvar o CSV final
submission.to_csv('data/submission.csv', index=False)
print("Arquivo submission.csv criado com sucesso!")