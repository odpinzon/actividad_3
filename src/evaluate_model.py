
import pandas as pd, joblib
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

df=pd.read_csv("../data/transmilenio_dataset.csv")
for c in df.columns:
    le=LabelEncoder()
    df[c]=le.fit_transform(df[c])

X=df.drop("Ocupacion",axis=1)
y=df["Ocupacion"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.3,random_state=42)

model=joblib.load("../models/decision_tree_model.pkl")
pred=model.predict(X_test)

print(classification_report(y_test,pred))
print("Matriz de confusion")
print(confusion_matrix(y_test,pred))
