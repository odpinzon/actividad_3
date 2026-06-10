
import pandas as pd, joblib
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

df=pd.read_csv("../data/transmilenio_dataset.csv")
encoders={}
for c in df.columns:
    le=LabelEncoder()
    df[c]=le.fit_transform(df[c])
    encoders[c]=le

X=df.drop("Ocupacion",axis=1)
y=df["Ocupacion"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.3,random_state=42)
model=DecisionTreeClassifier(max_depth=5,random_state=42)
model.fit(X_train,y_train)
pred=model.predict(X_test)
print("Accuracy:",accuracy_score(y_test,pred))
joblib.dump(model,"../models/decision_tree_model.pkl")
joblib.dump(encoders,"../models/label_encoders.pkl")
