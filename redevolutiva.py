
import random
import math
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
import pandas as pd
import numpy as np
import time

def inicializar_poblacion(tamano_poblacion, longitud_antigeno, rango_valores):
    return [[random.uniform(*rango_valores) for _ in range(longitud_antigeno)] for _ in range(tamano_poblacion)]

def sigmoide(sig):
   return 1 / (1 + np.exp(-sig))

def zinjf(vector_entrada,antigenos_entrada):
    bias = np.append(vector_entrada, 1)
   # bias= bias.T 
    zinj = np.dot(bias,antigenos_entrada) 
    return zinj
    
def yinkf(sig,antigenos_intermedia):
   bias=np.append(sig, 1)
   yink = np.dot(bias,antigenos_intermedia) 
   #print(yink)
   return yink

def errorparcial(vector,sig2):
   x1=x[vector, 4] #seleccion target
   tar=[]
   x1 = int(x1) 
   if x1 == 0:
     tar=[1,0,0]
   elif x1 == 1:  
     tar=[0,1,0]
   elif x1 == 2:
     tar=[0,0,1]

   error = (0.5)*np.sum((tar - sig2)**2)
   #e.append(error)
   return error

def aptitudfun(errortotal):
    #print(errortotal)
    errortotal = np.array(errortotal)
    return 1 / (1 + errortotal)

def selecciontorneo(aptitud,poblacion,k=2,torneo=2):

   aptitud = np.array(aptitud).reshape(-1, 1)
   poblacionapt = np.hstack((poblacion, aptitud))#combinar apt y poblacion
   
   seleccionados=[]
   
   for _ in range(k):
       elegidospordios = np.random.choice(len(poblacionapt), size=torneo, replace=False)
       duelo = poblacionapt[elegidospordios]
       ganador = duelo[np.argmax(duelo[:, -1])]
       seleccionados.append(ganador)
          
   return seleccionados,poblacionapt


def clonacion(n_clones,antigenosel):
   #clones=[]
   #for a in antigenosel:
    #  for _ in range(n_clones):
     #       clones.append(np.copy(a))
   #return clones
    antigenosel = np.array(antigenosel)
    clones = np.repeat(antigenosel, n_clones, axis=0)
    return clones


def mutacion(clones,tasa):
     
    #ruido = np.random.uniform(-tasa, tasa, size=clones[:, :-1].shape)
    #clonesmutados = np.clip(clones[:, :-1] + ruido, -1, 1)
    #return clonesmutados
   
    #antigenosmutados=[] 
    #for clon in clones: 
     # todos = clon[:-1] # menosapt 
      #apti= clon[-1] 
      #aptin = np.maximum(apti, 0.01) #normalizar
      #mutar=todos + (tasa_mutacion*(1/aptin)) 
      #mutadosdelimi = np.clip(mutar, -1, 1)#limitar 
      #antigenosmutados.append(mutadosdelimi) 
      
    #return np.array(antigenosmutados)


     #antigenosmutados=[] 
     #for clon in clones:
      #  todos = clon[:-1] 
      #  apti= clon[-1] 
       # ruido = np.random.uniform(-1, 1, size=todos.shape)
       # mutar=todos+(ruido*((tasa-(tasa*apti))**2))
       # antigenosmutados.append(mutar)

     #return np.array(antigenosmutados)
     
     antigenosmutados=[] 
     for clon in clones:
        todos = clon[:-1] 
        apti= clon[-1] 
        ruido = np.random.uniform(-1, 1, size=todos.shape)
        mascara = np.abs(todos) > 0.05
        binaria = mascara.astype(int)
        mutar=todos+(ruido*(tasa-(tasa*apti))*binaria)
        antigenosmutados.append(mutar)

     return np.array(antigenosmutados)

def matrizdeconfusion(vector,sig2):
   #print("holis")
   x1=test[vector, 4] #seleccion target
   tar=[]
   x1 = int(x1) 
   if x1 == 0:
     tar=[1,0,0]
   elif x1 == 1:  
     tar=[0,1,0]
   elif x1 == 2:
     tar=[0,0,1]

   indice_max = np.argmax(sig2)
   indice_max=int(indice_max)
   matriz_confusion[int(x1)][indice_max] += 1


  # error = (0.5)*np.sum((tar - sig2)**2)
   #e.append(error)

iris = load_iris()

y = pd.DataFrame(data=iris.data, columns=iris.feature_names)
y["target"] = iris.target

for n_experimento in range(31):
 print(n_experimento)
 x = y.groupby("target").sample(n=40)
 inicio = time.time()

 test = y.drop(x.index)
 test2=test.drop(columns=["target"])
 test2 = test2.to_numpy()
 test = test.to_numpy()

 x2= x.drop(columns=["target"])
 x1_array = x2.to_numpy() 
 x = x.to_numpy() 

 tamano_poblacion = 20
 longitud_antigeno = 59
 rango_valores = (-1,1)
 n_clones =5
 tasa_mutacion = 0.1

 matriz_confusion = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
   ]


 poblacion = inicializar_poblacion(tamano_poblacion, longitud_antigeno, rango_valores)
#for i in poblacion:
 #   print(i)

 generaciones = 1000
 erroresgeneracion = []
 for gen in range(generaciones):
 #e=[]
  etotal=[]
  tamano_poblacion = len(poblacion)  # o el valor fijo que uses
  etotal = np.zeros(tamano_poblacion)

  for p in range(len(poblacion)):
   errortotal = 0
   antigeno=np.array(poblacion[p])
   antigenos_entrada=antigeno[:35].reshape(5, 7)
   antigenos_intermedia=antigeno[35:59].reshape(8, 3)
   #print(antigenos_intermedia)
   for vector in range(len(x1_array)):
     zinj=zinjf(x1_array[vector],antigenos_entrada)
     sig=sigmoide(zinj)
     yink=yinkf(sig,antigenos_intermedia)
     sig2=sigmoide(yink)
     errortotal +=errorparcial(vector,sig2)
  
   #etotal.append(errortotal)  
   etotal[p] = errortotal
 

  aptitud=aptitudfun(etotal)
  antigenosel,poblacionapt=selecciontorneo(aptitud,poblacion,k=2,torneo=2)
#print(antigenosel)
  clones=clonacion(n_clones,antigenosel)
  #clones = np.array(clones)
  antimutados=mutacion(clones,tasa_mutacion)
  #etotal.clear()
  etotal_mutados = np.zeros(len(antimutados))
  for p in range(len(antimutados)):
   errortotal = 0
   antigenom=antimutados[p]
   #antigenom=np.array(antimutados[p])
   antigenos_entradamutados=antigenom[:35].reshape(5, 7)
   antigenos_intermediamutados=antigenom[35:59].reshape(8, 3)
   #print(antigenos_intermedia)
   for vector in range(len(x1_array)):
     zinj=zinjf(x1_array[vector],antigenos_entradamutados)
     sig=sigmoide(zinj)
     yink=yinkf(sig,antigenos_intermediamutados)
     sig2=sigmoide(yink)
     errortotal +=errorparcial(vector,sig2)
 
   #etotal.append(errortotal) 
   etotal_mutados[p] = errortotal

  aptitud2=aptitudfun(etotal_mutados)
  aptitudmuta= np.array(aptitud2).reshape(-1, 1)
  poblacionmutaapt = np.hstack((antimutados, aptitudmuta))

#print(poblacionmutaapt)
#print(aptitud2)
  poblacionconmutados = np.concatenate((poblacionmutaapt, poblacionapt), axis=0)
  indicesorden = np.argsort(poblacionconmutados[:, -1])[::-1]#ordena devolviendo indicesmayor amenos apt
  poblacionordenada = poblacionconmutados[indicesorden]#30

  poblacion = poblacionordenada[:20, :-1]#tomar 20 quitar apt
  mejor=poblacion[0]
 
  #print(gen)
  erroresgeneracion.append(np.mean(etotal))
 
 plt.figure()
 plt.plot(erroresgeneracion, label=f"Experimento {n_experimento+1}")
 plt.xlabel("Generación")
 plt.ylabel("Error promedio")
 plt.title(f"Experimento {n_experimento+1}")
 plt.legend()
 plt.grid(True)
 plt.savefig(f"graficaexperimento_{n_experimento+1}0_1.png")
 plt.close()

 etotal = []
 erroresgeneracion = []

 mejor = np.array(mejor)
 antigenos_entrada=mejor[:35].reshape(5, 7)
 antigenos_intermedia=mejor[35:59].reshape(8, 3)
   #print(antigenos_intermedia)
 for vector in range(len(test2)):
     zinj=zinjf(test2[vector],antigenos_entrada)
     sig=sigmoide(zinj)
     yink=yinkf(sig,antigenos_intermedia)
     sig2=sigmoide(yink)
     matrizdeconfusion(vector,sig2)
   # errorparcial(vector,sig2)
#errortotal=np.sum(e)
#etotal.append(errortotal) 
 for fila in matriz_confusion:
     print(fila)
 exatitud=((matriz_confusion[0][0] + matriz_confusion[1][1] + matriz_confusion[2][2])/int(len(test)))*100
 print(exatitud)
 fin = time.time()      # marca el fin

 print(f"Tiempo de ejecución: {fin - inicio:.2f} segundos")
 poblacion = []
 clones = []
 antimutados = []
 etotal = []
 erroresgeneracion = []
 matriz_confusion = np.zeros((3,3))
#print(poblacionconmutados)
#print(poblacionconmutados.shape)
#print(antimutados)
#print(indicemax)
#print(aptitud)
#print(antigenosel)
 #print(aptitud)
 #print("------")
#print(aptitud)
