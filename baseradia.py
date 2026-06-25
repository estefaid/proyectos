from sklearn.datasets import load_iris
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time



def actualizaciondepesos(wj,awjk,awok):
     wj[:-1, :] += awjk #menos la ultima fila      
     wj[-1, :] += awok # bias
     return wj

def awjkcalculo(xtarget,k,ykvector,fi,fi1,fi2,tasadeap):
   fisvector = np.array([fi,fi1,fi2])
   valor = xtarget[k, -1]
   x1 = int(valor) 
   if x1 == 0:
     tar=[1,0,0]
   elif x1 == 1:  
     tar=[0,1,0]
   elif x1 == 2:
     tar=[0,0,1]
   error = np.sum((tar - ykvector)**2)
   awjk=tasadeap*np.outer(fisvector, (tar - ykvector))
   awok=tasadeap * (tar - ykvector)
   return error,awjk,awok
   #print(awjk)


def ykcalculo(wj,fi,fi1,fi2):
    #columna0 = wj[:, 0]
    #multiplica0 = columna0[:-1] * fi #multiplica todos menos el ultimo que es el bias
    #yk0 = np.sum(multiplica0) + columna0[-1]
    
    #columna1 = wj[:, 1]
    #multiplica1 = columna1[:-1] * fi1 #multiplica todos menos el ultimo que es el bias
    #yk1 = np.sum(multiplica1) + columna1[-1]
    
    #columna2 = wj[:, 2]
    #multiplica2 = columna2[:-1] * fi2 #multiplica todos menos el ultimo que es el bias
    #yk2 = np.sum(multiplica2) + columna2[-1]

    #ykvector = np.array([yk0, yk1, yk2])
    fis = np.array([fi, fi1, fi2])  # vector
    inp = np.append(fis, 1.0)       # añadimos bias
    ykvector = inp.dot(wj)   
    return ykvector
    #print(yk0)
   


def calculodefis(centroidenuevo,x1_array,ri0,ri1,ri2,k):
   x1_array = x1_array[:, :-1]#  todas menos la ultima columna 
   sumatotal0 = 0
   sumatotal0 += np.sum((x1_array[k] - centroidenuevo[0])**2)

   fi =np.exp(-sumatotal0 / (2*(ri0**2)))#max(ri0**2, 1))

   sumatotal1 = 0
   sumatotal1 += np.sum((x1_array[k] - centroidenuevo[1])**2)

   fi1 = np.exp(-sumatotal1 / (2*(ri1**2) )  )#max(ri1**2, 1))

   sumatotal2 = 0
   sumatotal2 += np.sum((x1_array[k] - centroidenuevo[2])**2)

   fi2 = np.exp(-sumatotal2 / (2*(ri2**2)))#max(ri2**2, 1))
  #print(fi)
   #print(fi1)
   #print(fi2)
   total = fi + fi1 + fi2
   fi /= total
   fi1 /= total
   fi2 /= total
   return fi,fi1,fi2

def desviacionestandar(centroidenuevo):
  ci = centroidenuevo[0]
  ct = centroidenuevo[1]
  cs = centroidenuevo[2]
  #calculo 0 centroide 
  distct0 = np.linalg.norm(ci - ct)#distanciaeuclideana
  distcs0 = np.linalg.norm(ci - cs)
  ri0 = np.sqrt(distct0 * distcs0)
  #calculo 1 centroide 
  distct1 = np.linalg.norm(ct - ci)
  distcs1 = np.linalg.norm(ct - cs)
  ri1 = np.sqrt(distct1 * distcs1)
  #calculo 1 centroide 
  distct2 = np.linalg.norm(cs - ci)
  distcs2 = np.linalg.norm(cs - ct)
  ri2 = np.sqrt(distct2 * distcs2)
  return ri0,ri1,ri2

def centroidenew(centroideviejo,vectores):
    grupos = vectores[:, -1]   #  ultima columna 
    vectores = vectores[:, :-1] # menos la ultima columna
    centronuevo=[]
    for g in range(3):
      filasg = vectores[grupos == g, :-1]
      promediog = np.mean(filasg, axis=0)
      centronuevo.append(promediog)
    centronuevo = np.array(centronuevo)

    diferencia = centronuevo - centroideviejo
    diferenciaeuc = np.sqrt(np.sum(diferencia**2, axis=1))

    return centronuevo, diferenciaeuc

def xcentroide(centroides,x1_array,x2_array):
   x1_array = x1_array[:, :-1] # menos la ultima columna
   for i in range(len(x1_array)):
      distanciaspunto=[]
      for  c in (centroides):
        distancia = np.sqrt(np.sum((x1_array[i] - c) ** 2))
        distanciaspunto.append(distancia)
      indice_min = np.argmin(distanciaspunto)
      x2_array[i, -1] = indice_min #selecciona la ultima columna 
   #print(x2_array)
   return centroides, x2_array

iris = load_iris()
errortotal=[]
y = pd.DataFrame(data=iris.data, columns=iris.feature_names)
y["target"] = iris.target
for n_experimento in range(31):
 x = y.groupby("target").sample(n=40)
   #print(x1) 
 xtarget=x.to_numpy()
# el resto 
 test = y.drop(x.index)

#x2= x.drop(columns=["target"])
 x1_array = x.to_numpy() 
 x["grupo"] = 0 
 x2_array = x.to_numpy()


 wj= np.random.uniform(-1,1, size=(4, 3))

 centroidesiniciales = (
    y.groupby("target")
     .apply(lambda g: g.sample(n=1, random_state=None))
     .drop(columns=["target"])
     .to_numpy()
 )
 centroideviejo,vectores=xcentroide(centroidesiniciales,x1_array,x2_array)
 centroidenuevo,diferenciaeuc=centroidenew(centroideviejo,vectores)

 for i in range(1000):
   centroideviejo,vectores=xcentroide(centroidenuevo,x1_array,x2_array)
   centroidenuevo,diferenciaeuc=centroidenew(centroideviejo,vectores)
   if np.all(diferenciaeuc == 0):  
        print("the end-mcr")
        break 
#print(wj)
 ri0,ri1,ri2=desviacionestandar(centroidenuevo)
 tasadeap=0.01
 for iteraciones in range(10000):
  sum_error = 0
  for k in range(len(x1_array)):
    fi,fi1,fi2=calculodefis(centroidenuevo,x1_array,ri0,ri1,ri2,k)
    ykvector=ykcalculo(wj,fi,fi1,fi2)
    error,awjk,awok=awjkcalculo(x1_array,k,ykvector,fi,fi1,fi2,tasadeap)
    wj=actualizaciondepesos(wj,awjk,awok)
    sum_error += error  # acumula el error
  errortotal.append(sum_error)

 test3=test.to_numpy()
#test3= test.drop(columns=["target"])
#test3=test3.to_numpy()
 matriz_confusion = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
   ]
 for i in range(len(test3)):
    fi, fi1, fi2 = calculodefis(centroidenuevo, test3, ri0, ri1, ri2, i)
    #print(wjnuevo)
    ykvector = ykcalculo(wj, fi, fi1, fi2)
    
    indice_max = np.argmax(ykvector)
    target=int(test3[i,  -1])
    #print("ykvector:", ykvector, "target:", target)
    indicey=int(indice_max)
    matriz_confusion[target][indicey] += 1

 for fila in matriz_confusion:
    print(fila)
 exatitud=((matriz_confusion[0][0] + matriz_confusion[1][1] + matriz_confusion[2][2])/int(len(test)))*100
 print("Exactitud " + str(exatitud))

 plt.plot(errortotal, label="Error por iteración .3 ")
 plt.xlabel("iteración")
 plt.ylabel("Error total")
 plt.title("Error grafica")
 plt.legend()
 plt.grid(True)
 plt.savefig(f"grafica_corrida_{n_experimento}tasa 0.001.png")  # guarda archivo
 plt.close() 
 errortotal.clear()
#print(diferenciaeuc)