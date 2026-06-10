
import joblib,pandas as pd
model=joblib.load("../models/decision_tree_model.pkl")
encoders=joblib.load("../models/label_encoders.pkl")

caso={"Hora":7,"DiaSemana":"Lunes","Clima":"Soleado","Estacion":"Perdomo","BusesHora":20,"Evento":"No"}
df=pd.DataFrame([caso])
for c in df.columns:
    df[c]=encoders[c].transform(df[c])

pred=model.predict(df)
print("Ocupacion estimada:",encoders["Ocupacion"].inverse_transform(pred)[0])
