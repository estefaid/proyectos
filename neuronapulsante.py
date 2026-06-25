import random
import math
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
import pandas as pd
import numpy as np
import time

def inicializar_poblacion(tamaño_poblacion, longitud_antigeno, rango_valores):
    return [[random.uniform(*rango_valores) for _ in range(longitud_antigeno)] for _ in range(tamaño_poblacion)]

def calculoi(p,xvector,teta):
    i = teta * np.dot(p, xvector)
    return i

def calculopicos(vi,i,a,b,h,t,c,vth):
    picos=0
    for tiempo in range(t): 
      virango=vi+(h*(i+a-(b*vi)))
      #print(virango)
      if virango >= vth:
          picos+=1
          vi=c
      else:
          vi=virango
      #print(picos)
    return picos

def calculofrj(picos,t):
    frj=picos/t
    #print(frj)
    return frj

def calculosdfr(clases,frj):
    sd0 = np.std(frj[clases== 0], ddof=1)#desviacionmuestral
    sd1 = np.std(frj[clases== 1], ddof=1)
    sd2 = np.std(frj[clases== 2], ddof=1)
    #print(sd0)
    #print(sd1)
    #print(sd2)
    return sd0,sd1,sd2

def calculofitness(sd0,sd1,sd2,afr0,afr1,afr2):
    distancia = ( abs(afr0 - afr1) + abs(afr0 - afr2) + abs(afr1 - afr2) )
    fi=(1/distancia)+(sd0+sd1+sd1+sd2)
    #print(fi)
    return fi

def calculoapt(f):
    f = np.array(f)
    return 1/(1+f)

def selecciontorneos(antigenos,k=2,torneo=2):
    seleccionados=[]
    for _ in range(k):
      indices = np.random.choice(len(antigenos), size=2, replace=False)
      a, b = antigenos[indices]    
      if a[-1] > b[-1]:
        seleccionados.append(a)
      else:
         seleccionados.append(b)
    return seleccionados
    
    
def clonacion(n_clones,seleccionados):
    clones = np.repeat(seleccionados, n_clones, axis=0)
    return clones

def mutacion(clones,tasa_mutacion):
    antigenosmutados=[] 
    for clon in clones:
        todos = clon[:-1] 
        apti= clon[-1] 
        ruido = np.random.uniform(-1, 1, size=todos.shape)
        mascara = np.abs(ruido) > 0.05
        binaria = mascara.astype(int)
        mutar=todos+(ruido*(tasa_mutacion-(tasa_mutacion*apti))*binaria)
        antigenosmutados.append(mutar)
    return antigenosmutados
    
    
    
iris = load_iris()
y = pd.DataFrame(data=iris.data, columns=iris.feature_names)
y["target"] = iris.target


for n_experimento in range(31):
  inicio = time.time()
  x = y.groupby("target").sample(n=40)  
  test = y.drop(x.index)
  test2=test.drop(columns=["target"])
  #test2["frj"] = 0.0
  test2=test2.to_numpy()
  test=test.to_numpy()

   
  x2= x.drop(columns=["target"])    
  x["frj"] = 0.0
  x = x.to_numpy() 
  x2=x2.to_numpy()
  
  tamaño_poblacion = 20
  longitud_antigeno = 4
  rango_valores = (0,1)
  n_clones =5
  tasa_mutacion = 0.01
  teta=0.1
  vi=-60
  a=0.5
  b=-0.001
  c=-50
  h=1
  t=1000
  vth=50
  k=2
  torneo=2
  
  pesos=inicializar_poblacion(tamaño_poblacion,longitud_antigeno,rango_valores)

  for experimento in range(1000):
   #print(experimento)
   f=[]
   fmutados=[]  
   for p in pesos:
     
     for id,xvector in enumerate(x2):
       i=calculoi(p,xvector,teta)
       picos=calculopicos(vi,i,a,b,h,t,c,vth)
       frj=calculofrj(picos,t)
       x[id, -1] = frj
     clases= x[:, -2].astype(int)  # penultima columna
     frj = x[:, -1]                  # ultima columna
     afr0 = frj[clases== 0].mean()
     afr1 = frj[clases == 1].mean()
     afr2 = frj[clases == 2].mean()
    #print(clases)
     sd0,sd1,sd2=calculosdfr(clases,frj)
     fitness=calculofitness(sd0,sd1,sd2,afr0,afr1,afr2)
     f.append(fitness)
  #print(f)
   aptitud=calculoapt(f)
  #print(aptitud)
   
   fcolumna = np.array(aptitud).reshape(-1, 1) 
   pesosarray = np.array(pesos)            
   antigenos = np.hstack((pesosarray, fcolumna))
  #print(antigenos)
   seleccionados=selecciontorneos(antigenos,k,torneo)
   clones=clonacion(n_clones,seleccionados)
   mutados=mutacion(clones,tasa_mutacion)
  
   
   for p in mutados:
     for id,xvector in enumerate(x2):
       i=calculoi(p,xvector,teta)
       picos=calculopicos(vi,i,a,b,h,t,c,vth)
       frj=calculofrj(picos,t)
       x[id, -1] = frj
      #print(frj)
     clases= x[:, -2].astype(int)  # penultima columna
     frj = x[:, -1]                  # ultima columna
     afr0 = frj[clases== 0].mean()
     afr1 = frj[clases == 1].mean()
     afr2 = frj[clases == 2].mean()
    #print(clases)
     sd0,sd1,sd2=calculosdfr(clases,frj)
     fitness=calculofitness(sd0,sd1,sd2,afr0,afr1,afr2)
     fmutados.append(fitness)
  #print(f)
   aptitudmutados=calculoapt(fmutados)
  #print(aptitud)
   fmutadoscolumna = np.array(aptitudmutados).reshape(-1, 1) 
   mutadosarray = np.array(mutados)            
   antigenosmutados= np.hstack((mutadosarray, fmutadoscolumna))
  #print(antigenos)
   antigenostotales= np.vstack((antigenosmutados, antigenos))
   #print(antigenostotales)
   idx = np.argsort(antigenostotales[:, -1])[::-1] #ordenarlos
   antigenostotales = antigenostotales[idx]
   pesos=antigenostotales[:20, :-1]

  #print(antigenostotales)
  mejor=antigenostotales[0,:-1]
  mejor = np.array(mejor, dtype=float)


  for id,xvector in enumerate(x2):
       i=calculoi(mejor,xvector,teta)
       picos=calculopicos(vi,i,a,b,h,t,c,vth)
       frj=calculofrj(picos,t)
       x[id, -1] = frj
  clases= x[:, -2].astype(int)  # penultima columna
  frj = x[:, -1]                  # ultima columna
  afr0 = frj[clases== 0].mean()
  afr1 = frj[clases == 1].mean()
  afr2 = frj[clases == 2].mean()
  
  #parte de la prueba 
  matriz_confusion = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
   ]
  for id,xvector in enumerate(test2):
       distancia=[]
       i=calculoi(mejor,xvector,teta)
       picos=calculopicos(vi,i,a,b,h,t,c,vth)
       frj=calculofrj(picos,t)
       distancia0 = np.linalg.norm(afr0-frj)
       distancia1= np.linalg.norm(afr1-frj)
       distancia2= np.linalg.norm(afr2-frj)
       distancia.append([distancia0, distancia1, distancia2])
       indice_min = np.argmin(distancia)
       x1=test[id, 4] #seleccion target
       matriz_confusion[int(x1)][indice_min] += 1


  for fila in matriz_confusion:
         print(fila)
  exatitud=((matriz_confusion[0][0] + matriz_confusion[1][1] + matriz_confusion[2][2])/int(len(test)))*100
  print(exatitud)
  fin = time.time()
  print(f"Tiempo de ejecución: {fin - inicio:.2f} segundos")