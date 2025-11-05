import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt
caminho_arquivo = r"C:\Users\rafae\OneDrive\Área de Trabalho\PI_UNIVESP\acidentes-por-queimadas-e-neblina.xlsx"
df = pd.read_excel(caminho_arquivo)
coluna_causa = "CAUSA"
df["teve_vitimas"] = (
    df["VÍT. LEVES"].fillna(0) +
    df["VÍT. GRAVES"].fillna(0) +
    df["VÍT. FATAIS"].fillna(0)
).apply(lambda x: 1 if x > 0 else 0)
colunas = ["ANO", coluna_causa]
df[coluna_causa] = df[coluna_causa].astype(str).str.lower()
df[coluna_causa] = df[coluna_causa].astype("category").cat.codes
X = df[colunas]
y = df["teve_vitimas"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
modelo.fit(X_train, y_train)
acuracia = modelo.score(X_test, y_test)
print(f"\nAcurácia do modelo: {acuracia:.2f}")
plt.figure(figsize=(10, 6))
plot_tree(modelo, feature_names=colunas, class_names=["Sem vítimas", "Com vítimas"], filled=True)
plt.title("Árvore de decisão - Acidentes com Vítimas")
plt.show()
novo = pd.DataFrame({
    coluna_causa: [df[coluna_causa].unique()[0]]
})
