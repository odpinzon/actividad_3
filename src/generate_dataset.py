
import pandas as pd, random
estaciones=["Portal Sur","Perdomo","Madelena","Sevillana","Venecia","General Santander","Alqueria","Comuneros","Santa Isabel","Ricaurte","CAD","Paloquemao","Carrera 43","Escuela Militar","Carrera 47","Ferias"]
dias=["Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo"]
climas=["Soleado","Nublado","Lluvia"]
datos=[]
for _ in range(200):
    hora=random.randint(5,22)
    dia=random.choice(dias)
    clima=random.choice(climas)
    estacion=random.choice(estaciones)
    buses=random.randint(5,25)
    evento=random.choice(["Si","No"])
    ocupacion="Media"
    if hora in [6,7,8,17,18,19]: ocupacion="Alta"
    if estacion in ["Perdomo","Ricaurte","Portal Sur","Venecia"] and ocupacion=="Media": ocupacion="Alta"
    if evento=="Si": ocupacion="Alta"
    if dia=="Domingo" and hora<12: ocupacion="Baja"
    if buses<8: ocupacion="Baja"
    if clima=="Lluvia" and ocupacion=="Media": ocupacion="Alta"
    datos.append([hora,dia,clima,estacion,buses,evento,ocupacion])
df=pd.DataFrame(datos,columns=["Hora","DiaSemana","Clima","Estacion","BusesHora","Evento","Ocupacion"])
df.to_csv("../data/transmilenio_dataset.csv",index=False)
print("Dataset generado:",len(df))
