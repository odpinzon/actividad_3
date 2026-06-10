
import pandas as pd, joblib, matplotlib.pyplot as plt
from sklearn import tree
model=joblib.load("../models/decision_tree_model.pkl")
df=pd.read_csv("../data/transmilenio_dataset.csv")
plt.figure(figsize=(18,10))
tree.plot_tree(model,feature_names=list(df.columns[:-1]),filled=True)
plt.savefig("../docs/arbol_decision.png",bbox_inches="tight")
plt.show()
