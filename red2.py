from sklearn.datasets import load_iris
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time

#zin=[]
#wj=[]
#yin=[]
errortotal=[]
errorvector=[]
def inicializacionpesos(a,b):
  vi= np.random.uniform(a, b, size=(5, 7))
  #print(vi)
  #wj = np.random.uniform(a, b, size=(3, 7))
  #print(wj)
  return vi

def inicializacionpesos2(a,b):
  wj= np.random.uniform(a, b, size=(8, 3))
  #print(wj)
  #wj = np.random.uniform(a, b, size=(3, 7))
  #print(wj)
  return wj


def zinfeedforward(vector,vi,x1_col):
  #x1=x.iloc[[vector]]
  #print(x1)
  #x1= x1.drop(columns=["target"])#eliminamos 
  #x1_col["bias"] = 1
  bias = np.append(x1_col, 1)
  #x1_array = x1.to_numpy()
  #x1_col = x1_array.T #convertirlo a columna
  #print(vi)
  #totalz=vi*x1_col
  suma_columnas = np.dot(bias,vi)
  #print(totalz)
  #print(suma_columnas)
  
  return suma_columnas


def yinfeedforward(zj,wj):
   bias = np.append(zj, 1)
   #zj_col=bias.T
   #print(zin_col)
   #zj_col = zj_col.reshape(-1,1)
   #yintotal= zj_col*wj
   suma_columnasy = np.dot(bias,wj)
   #print(yintotal)
   return suma_columnasy


def valuarsigmoide(val):
  return 1 / (1 + np.exp(-val))

def errorparcial(vector,yk):
   x1=x.iloc[vector,4]#seleccion target
   tar=[]
   x1 = int(x1) 
   if x1 == 0:
     tar=[1,0,0]
   elif x1 == 1:  
     tar=[0,1,0]
   elif x1 == 2:
     tar=[0,0,1]

   error = (0.5)*np.sum((tar - yk)**2)
   errorvector.append(error)
   #print(error)
   return tar


def dkcalculo(yk,target):
  dk=(target-yk)*(yk*(1-yk))
  #print(dk)
  return dk


def awjkcalculo(dk,zj,delta):
   zj = np.array(zj) 
   zj= zj.reshape(-1, 1)         # (7,1)
   dk = np.array(dk) 
   dk = dk.reshape(1, -1)
   awjk = delta * zj*dk
  # print(awjk)
   return awjk


def aw0jkcalculo(dk,delta):
   awoj=dk*delta
   return awoj

def dinjfuncion(dk,wj):
 pesos = wj[:-1, :]       # 7x3
 #biaspesos = wj[-1, :]
 
 dinj = np.dot(pesos, dk)
 #print(dk)
 #print(pesos)
 #print(dinj)
 return dinj

def djfuncion(dinj,zj):
  dj=dinj*((1-zj)*zj)
  #print(dinj)
  #print(zj)
  #print(dj)
  return dj


def avijkcalculo(dj,delta,vector,x1_col):
 # x1=x.iloc[[vector]]#print(x1) 
  #x1= x1.drop(columns=["target"]) 
  #x1_array = x1.to_numpy() 
  #x1_col = x1_array.T 
  avij=delta*np.outer(x1_col,dj) 
  return avij


def avojcalculo(dj,delta):
   avoj=dj*delta
   return avoj



def ajustedepesosw(wj,awjk,aw0k):
   wj[:-1, :] += awjk       
   wj[-1, :] += aw0k # bias
   return wj


def ajustedepesosv(vi,avij,avoj):
   vi[:-1, :] += avij     
   vi[-1, :] += avoj # bias
   return vi

def redfinal(wja,via):
  matriz_confusion = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
   ]
  for vector in range(len(test)):
   test1=test.iloc[[vector]]
   #print(x1)
   test1= test1.drop(columns=["target"])#eliminamos 
   test1["bias"] = 1
   test1_array = test1.to_numpy()
   test1_col = test1_array.T #convertirlo a columna
   #print(vi)
   totalz=via*test1_col
   zin = np.sum(totalz, axis=0)
   zj=1 / (1 + np.exp(-zin))

   bias = np.append(zj, 1)
   zj_col=bias.T
   #print(zin_col)
   zj_col = zj_col.reshape(-1,1)
   yintotal= zj_col*wja
   yin = np.sum(yintotal, axis=0)
   yk=1 / (1 + np.exp(-yin))
   indice_max = np.argmax(yk)

  
   target=int(test.iloc[vector,4])
   indicey=int(indice_max)
   matriz_confusion[target][indicey] += 1


  for fila in matriz_confusion:
    print(fila)
  exatitud=((matriz_confusion[0][0] + matriz_confusion[1][1] + matriz_confusion[2][2])/int(len(test)))*100
  print("Exactitud " + str(exatitud))
  



def principal(iteraciones,delta,numero_corrida):
  vi_ini = inicializacionpesos(a=-1, b=1)  
  vi = np.array(vi_ini, dtype=float)
  #print(vi)
  wj_ini = inicializacionpesos2(a=-1, b=1)  
  wj = np.array(wj_ini, dtype=float)
  #print(wj)
  errortotal.clear() 
  for i in range(iteraciones):
    errorvector.clear() 
    
    for vector in range(len(x)):
      x1=x1_array[vector]#print(x1) 
      x1_col = x1.T 
      zin=zinfeedforward(vector,vi,x1_col)
      zj=valuarsigmoide(zin)
      yin=yinfeedforward(zj,wj)
      yk=valuarsigmoide(yin)
      target=errorparcial(vector,yk)
      dk=dkcalculo(yk,target)
      awjk=awjkcalculo(dk,zj,delta)
      aw0k=aw0jkcalculo(dk,delta)
      dinj=dinjfuncion(dk,wj)
      dj=djfuncion(dinj,zj)
      avij=avijkcalculo(dj,delta,vector,x1_col)
      avoj=avojcalculo(dj,delta)
      #print(-----------------------etapa ajuste de pesos-------------)
      wja=ajustedepesosw(wj,awjk,aw0k)
      via=ajustedepesosv(vi,avij,avoj)
    
    sum=np.sum(errorvector)
    errortotal.append(sum)
    #print("iteracion" + str(i))
    #for vectorzin in range(len(zin))
    #print(zin)
  redfinal(wja,via)
  plt.plot(errortotal, label="Error por iteración .3 ")
  plt.xlabel("iteración")
  plt.ylabel("Error total")
  plt.title("Error grafica")
  plt.legend()
  plt.grid(True)
  plt.savefig(f"grafica_corrida_{numero_corrida}_ts03.png")  # guarda archivo
  plt.close() 
  errortotal.clear()
  #plt.show()

iris = load_iris()

y = pd.DataFrame(data=iris.data, columns=iris.feature_names)
y["target"] = iris.target

for n_experimento in range(31):
   x = y.groupby("target").sample(n=40)
   #print(x1) 
   
# El resto 
   test = y.drop(x.index)
   x2= x.drop(columns=["target"])
   x1_array = x2.to_numpy() 
   print("Numero de experimento..........."+ str(n_experimento))
  
   inicio = time.time()

   principal(iteraciones=10000,delta=0.3,numero_corrida=n_experimento)

   fin = time.time()      # marca el fin

   print(f"Tiempo de ejecución: {fin - inicio:.2f} segundos")


