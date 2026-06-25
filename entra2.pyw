import numpy as np
import pandas as pd 
import openpyxl
from openpyxl import load_workbook
import time 
import xlrd
from tabulate import tabulate 
import pyodbc
import mysql.connector
import datetime
from datetime import datetime
import sys
import msvcrt
import os
import os.path
import warnings
import babel.numbers
import tkinter as tk
from tkinter import ttk
from IPython.display import display
from tkinter import *
from tkcalendar import Calendar
import base64
import PIL.Image as Image
import io
from PyQt5 import QtWidgets, QtCore
import webbrowser
from ttkwidgets.autocomplete import AutocompleteEntry
warnings.filterwarnings('ignore')

direccion_servidor = 'SVRGIGALEON'
nombre_bd = 'inventario'
nombre_usuario = 'sa'
password = 'newpwd'
try:
  conexion = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER=' + direccion_servidor+';DATABASE='+nombre_bd+';UID='+nombre_usuario+';PWD=' + password)
    # OK! conexión exitosa
    #print("conexión exitosa")
except Exception as e:
    # Atrapar error
     print("Ocurrió un error al conectar a SQL Server: ", e)
  
cursor = conexion.cursor()  
def ingc():
    desv=dess.get()
    compv=compp.get()
    empv=empp.get()
    volv=voltt.get()
    valv=vall.get()
    monv=rvv.get()
    mpnv=mpnn.get()
    prv=provv.get()
    cantv=cantt.get()
    ubiv=ubii.get()
    cosv=coss.get()
    nowin = datetime.now()
    act=("SELECT * FROM componentes")
    dfcom=pd.read_sql(act,conexion)
    ff=len(dfcom)+1
    fol=str('COM'+ str(ff))
    insc = "INSERT INTO Componentes (fecha,fila,folio,descripcion,componente,empaquetado,voltaje,valor,montaje,[numero de parte],proveedor,cantidad,ubicacion,equipo,[orden de compra],costo) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"
    valc =(nowin,ff,fol,desv,compv,empv,volv,valv,monv,mpnv,prv,cantv,ubiv.upper(),'inventario','desconocido',cosv)
    cursor.execute(insc, valc)
    conexion.commit()
    root4=tk.Toplevel()
    root4.geometry("400x300") 
    root4.title("Entrada Equipo")
    l1 = Label(root4,text = 'Componente ingresado con éxito',font=("arial italic", 15),background = "red",fg='white').place(x =50,y = 40)
    l2 = Label(root4,text = 'Componente'+' '+fol,font=("arial italic", 20)).place(x =50,y = 80)
    l3 = Label(root4,text = 'Ubicación'+' '+ubiv.upper(),font=("arial italic", 20)).place(x =50,y =120) 
 
def comso():
     #print('holahhhh')
    txt1="select * from Componentes"
    dfrep=pd.read_sql(txt1,conexion)
    li=list(dfrep['descripcion'])
    res = []
    for val in li:
     if val != None :
        res.append(val)
    li1=list(dfrep['componente'])
    res1= []
    for val1 in li1:
     if val1 != None :
        res1.append(val1)   
    
    li2=list(dfrep['empaquetado'])
    res2= []
    for val2 in li2:
     if val2 != None :
        res2.append(val2)   
    li3=list(dfrep['voltaje'])
    res3= []
    for val3 in li3:
     if val3 != None :
        res3.append(val3)  
    li4=list(dfrep['valor'])
    res4= []
    for val4 in li4:
     if val4 != None :
        res4.append(val4) 
    li5=list(dfrep['numero de parte'])
    res5= []
    for val5 in li5:
     if val5 != None :
        res5.append(val5)   
    li6=list(dfrep['proveedor'])
    res6= []
    for val6 in li6:
     if val6 != None :
        res6.append(val6)   
    li7=list(dfrep['ubicacion'])
    res7= []
    for val7 in li7:
     if val7 != None :
        res7.append(val7)   
    root3=tk.Toplevel()
    root3.geometry("400x350") 
    root3.title("Entrada Componente")
    ena1 = AutocompleteEntry( root3, width=25, font=('arial italic',10),textvariable=dess, completevalues=res).place(x=110,y=20)
      #e1= Entry(root3, width = 25,textvariable=des).place(x =110, y = 20)
    ena2 = AutocompleteEntry( root3, width=15, font=('arial italic',10),textvariable=compp, completevalues=res1).place(x=110,y=40)
     #e2= Entry(root3, width = 15,textvariable=comp).place(x =110, y = 40)
    ena3 = AutocompleteEntry( root3, width=10, font=('arial italic',10),textvariable=empp, completevalues=res2).place(x=110,y=60)
     #e3= Entry(root3, width = 10,textvariable=emp).place(x =110, y = 60)
    ena4 = AutocompleteEntry( root3, width=15, font=('arial italic',10),textvariable=voltt, completevalues=res3).place(x=110,y=80)
     #e4= Entry(root3, width = 15,textvariable=volt).place(x =110, y = 80)
    ena5 = AutocompleteEntry( root3, width=15, font=('arial italic',10),textvariable=vall, completevalues=res4).place(x=110,y=100)
    #e5= Entry(root3, width = 15,textvariable=val).place(x =110, y = 100)
    # e6= Entry(root3, width = 5,textvariable=mon).place(x =110, y = 120)
    ena6 = AutocompleteEntry( root3, width=25, font=('arial italic',10),textvariable=mpnn, completevalues=res5).place(x=110,y=160)
    #e7= Entry(root3, width = 25,textvariable=mpn).place(x =110, y = 140)
    ena7 = AutocompleteEntry( root3, width=15, font=('arial italic',10),textvariable=provv, completevalues=res6).place(x=110,y=180)
    #e8= Entry(root3, width = 15,textvariable=prov).place(x =110, y = 160)
    ena8 = AutocompleteEntry( root3, width=5, font=('arial italic',10),textvariable=ubii, completevalues=res7).place(x=110,y=220)
    e9= Entry(root3, width = 10,textvariable=cantt).place(x =110, y = 200)
    #e10= Entry(root3, width = 5,textvariable=ubi).place(x =110, y = 200)
    e11= Entry(root3, width = 10,textvariable=coss).place(x =110, y = 240)
    button1=Button(root3,text = "Ingresar",height =2,bg='red',fg='white', width =10, command=ingc).place(x = 150, y =270)
    l = Label(root3,text = 'Descripción').place(x =40,y = 20)
    l1 = Label(root3,text = 'Componente').place(x =33,y = 40)
    l2 = Label(root3,text = 'Empaque').place(x =53,y = 60)
    l3 = Label(root3,text = 'Voltaje').place(x =65,y =80)
    l4 = Label(root3,text = 'Valor').place(x =73 ,y= 100)
    l5 = Label(root3,text = 'Montaje').place(x =57 ,y= 130)
    l6 = Label(root3,text = 'Mpn').place(x =75 ,y= 160)
    l7 = Label(root3,text = 'Proveedor').place(x =47 ,y= 180)
    l8 = Label(root3,text = 'Cantidad').place(x =55 ,y= 200)
    l9 = Label(root3,text = 'Ubicación').place(x =50 ,y= 220)
    l10 = Label(root3,text = 'Costo').place(x =70 ,y= 240)  
    rd1 = tk.Radiobutton(root3, text='SMD',variable=rvv, value='SMD').place(x =123 , y =130)
    rd2 = tk.Radiobutton(root3, text='PTH',variable=rvv, value='PTH').place(x =180, y = 130)
def eq():
     #tabla1="select * from equipos"
     #dfe=pd.read_sql(tabla1,conexion)
     #for d in range(1,160,1):
      #act=("SELECT ubicaciones FROM ubicaciones WHERE fila=%s "%d)
      #act2=pd.read_sql(act,conexion)
      #dd=act2.loc[0,'ubicaciones']
      #conexion.commit()
      #bus2=dd in dfe.values
      #if bus2==False :
       #print(dd)
       #break 
     #print('jeje')  
     
     txt1="select * from Equipos"
     dfrep=pd.read_sql(txt1,conexion)
     li=list(dfrep['vendedor'])
     res = []
     for val in li:
       if val != None :
        res.append(val)
     li1=list(dfrep['cliente'])
     res1 = []
     for val1 in li1:
       if val1 != None :
        res1.append(val1)
     li2=list(dfrep['locacion'])
     res2 = []
     for val2 in li2:
       if val2 != None :
        res2.append(val2)
     li3=list(dfrep['equipo'])
     res3 = []
     for val3 in li3:
       if val3 != None :
        res3.append(val3)
     li4=list(dfrep['marca'])
     res4 = []
     for val4 in li4:
       if val4 != None :
        res4.append(val4)
     li5=list(dfrep['modelo'])
     res5= []
     for val5 in li5:
       if val5 != None :
        res5.append(val5)
     root1=tk.Toplevel()
     root1.geometry("400x300") 
     root1.title("Entrada Equipo")
     l1 = Label(root1,text = 'Vendedor').place(x =53,y = 40)
     l2 = Label(root1,text = 'Cliente').place(x =63,y = 60)
     l3 = Label(root1,text = 'Locación').place(x =55,y =80)
     l4 = Label(root1,text = 'Equipo').place(x =65 ,y= 100)
     l5 = Label(root1,text = 'Marca').place(x =68 ,y= 120)
     l6 = Label(root1,text = 'Modelo').place(x =63 ,y= 140)
     l7 = Label(root1,text = 'n° de serie').place(x =45 ,y= 160)
     l9 = Label(root1,text = 'Diagnóstico').place(x =40 ,y= 180)
     l8 = Label(root1,text = 'Comentarios').place(x =37 ,y= 200)
     ena1 = AutocompleteEntry( root1, width=10, font=('arial italic',10),textvariable=ven, completevalues=res).place(x=110,y=40)
     #e1= Entry(root1, width = 10,textvariable=ven).place(x =110, y = 40)
     ena2 = AutocompleteEntry( root1, width=10, font=('arial italic',10),textvariable=cli, completevalues=res1).place(x=110,y=60)
     #e2= Entry(root1, width = 10,textvariable=cli).place(x =110, y = 60)
     ena3 = AutocompleteEntry( root1, width=10, font=('arial italic',10),textvariable=loc, completevalues=res2).place(x=110,y=80)
    # e3= Entry(root1, width = 15,textvariable=loc).place(x =110, y = 80)
     ena4 = AutocompleteEntry( root1, width=10, font=('arial italic',10),textvariable=eeq, completevalues=res3).place(x=110,y=100)
     #e4= Entry(root1, width = 10,textvariable=eeq).place(x =110, y = 100)
     ena5 = AutocompleteEntry( root1, width=10, font=('arial italic',10),textvariable=mar, completevalues=res4).place(x=110,y=120)
  #   e5= Entry(root1, width = 20,textvariable=mar).place(x =110, y = 120)
     ena6 = AutocompleteEntry( root1, width=10, font=('arial italic',10),textvariable=mod, completevalues=res5).place(x=110,y=140)
     #e6= Entry(root1, width = 20,textvariable=mod).place(x =110, y = 140)
     e7= Entry(root1, width = 20,textvariable=nse).place(x =110, y = 160)
     e8= Entry(root1, width = 20,textvariable=dia).place(x =110, y = 180)
     e9= Entry(root1, width = 20,textvariable=come).place(x =110, y = 200)
     button3=Button(root1,text = "Ingresar",height =2,bg='red',fg='white', width =10, command=ing).place(x = 150, y =250)
     rd1 = tk.Radiobutton(root1, text='Baja',variable=rv, value='baja').place(x =250 , y =110)
     rd2 = tk.Radiobutton(root1, text='Media',variable=rv, value='media').place(x =250, y = 130)
     rd3 = tk.Radiobutton(root1, text='Alta',variable=rv, value='alta').place(x =250, y = 150)
     rd4 = tk.Radiobutton(root1, text='Urgente',variable=rv, value='urgente').place(x =250, y = 170)
     labelValue = tk.Label(root1, text='Prioridad:').place(x =250, y = 90)
def ing():
  
  venv=ven.get()
  cliv=cli.get()
  locv=loc.get()
  eeqv=eeq.get()
  marv=mar.get()
  modv=mod.get()
  nsev=nse.get()
  diav=dia.get()
  comv=come.get()
  rvv=rv.get()
  tabla1="select * from equipos"
  dfe2=pd.read_sql(tabla1,conexion)#--------------------------------
  filul=len(dfe2)
  nuefil=filul+1+2084 #-----------------------------------------
  folnu=str('E'+ str(nuefil))
  folnu3=str(folnu).upper()
  noweq = datetime.now()
  for d in range(1,160,1):
    act=("SELECT ubicaciones FROM ubicaciones WHERE fila=%s "%d)
    act2=pd.read_sql(act,conexion)
    dd=act2.loc[0,'ubicaciones']
    conexion.commit()
    bus2=dd in dfe2.values
    if bus2==False :
     uu=dd
     break 
  et=open('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\etiqueta.txt','w')                                                                    
  #('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\etiqueta.txt','w')                                                                  

  #---------------      #
  et.write(folnu +','+ venv + ',' +str(noweq))
  et.close()
  os.startfile('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\etiqueta.lbx',"print") 
  #('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\etiqueta.lbx', "print")

  ins = "INSERT INTO equipos (Fila,folio,cliente,locacion,equipo,marca,modelo,[n de serie],[fecha de ingreso],vendedor,prioridad,[diagnostico inicial],ingeniero,estatus,comentarios,ubicacion) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"
  val = (nuefil,folnu3,cliv.lower(),locv,eeqv.lower(),marv,modv,nsev,noweq,venv.upper(),rvv.upper(),diav,"N/A","inventario",comv,uu)
  cursor.execute(ins, val)
  conexion.commit()
  root2=tk.Toplevel()
  root2.geometry("400x300") 
  root2.title("felicidades")
  l1 = Label(root2,text = 'Equipo ingresado con exito',font=("arial italic", 18),background = "red",fg='white').place(x =50,y = 40)
  l2 = Label(root2,text = 'Folio'+' '+folnu3,font=("arial italic", 20)).place(x =50,y = 80)
  l3 = Label(root2,text = 'Ubicación'+' '+dd.upper(),font=("arial italic", 20)).place(x =50,y =120)
  #print('\n FOLIO NUEVO GENERADO',folnu)
  #print('Ubicación asignada',dd)
  #print('\n-----------Equipo almacenado correctamente =)------------------\n\n\n') 

def com():
    #print('jeje')
    bom="select * from pedidos"
    bom1=pd.read_sql(bom,conexion)
    o=pd.DataFrame(set(bom1['orden de compra']))
    o3=pd.DataFrame.dropna(o)
    #print(o3)
    class tabla():
     def __init__(self):
         self.w = tk.Toplevel()
         self.w.geometry("250x270")
         self.tv=ttk.Treeview(self.w,columns=(1),show='headings',height=5)
         self.tv.pack() 
         self.tv.place(x=20,y=0)
         self.tv.heading(1,text='orden de compra')
        
         
         o2=len(o3)
         for i in range (o2):
           self.idd=i
           self.item=self.tv.insert('',i,values=(o3.iloc[i,0]),iid=self.idd)
         
         self.tv.bind("<<TreeviewSelect>>",self.OnDoubleClick)
         
     def OnDoubleClick(self,event):
         self.w.geometry("1250x270")
         canvas = Canvas(self.w, width=800, height=390).place(x=0,y=130)
         i=self.tv.focus(item=0)
         self.ii=self.tv.selection()
         self.i2=self.ii.__str__()
         pp=self.i2.replace('(','')
         pp1=pp.replace(')','')
         pp2=pp1.replace(',','')
         var=pp2.replace("'",'')
         self.vari=int(var) 
         osel=o3.iloc[self.vari,0]
         busqueda="select * from pedidos where [orden de compra] like '%s' " % (osel)
         self.busqu1=pd.read_sql(busqueda,conexion)
         self.tv2=ttk.Treeview(self.w,columns=(0,1,2,3,4,5,6,7,8,9,10,11),show='headings',height=5)
         self.tv2.pack() 
         self.tv2.place(x=200,y=0)
         self.tv2.column(0,width=60)
         self.tv2.column(1,width=90)
         self.tv2.column(2,width=60)
         self.tv2.column(3,width=200)
         self.tv2.column(4,width=50)
         self.tv2.column(5,width=50)
         self.tv2.column(6,width=60)
         self.tv2.column(7,width=110)
         self.tv2.column(8,width=70)
         self.tv2.column(9,width=100)
         self.tv2.column(10,width=60)
         self.tv2.column(11,width=110)
         self.tv2.heading(0,text='Equipo')
         self.tv2.heading(1,text='Componente')
         self.tv2.heading(2,text='Empaque')
         self.tv2.heading(3,text='Descripción')
         self.tv2.heading(4,text='Voltaje')
         self.tv2.heading(5,text='Valor')
         self.tv2.heading(6,text='Montaje')
         self.tv2.heading(7,text='MPN')
         self.tv2.heading(8,text='Proveedor')
         self.tv2.heading(9,text='Fecha de llegada')
         self.tv2.heading(10,text='Cantidad')
         self.tv2.heading(11,text='orden de compra')
         tameqv=len(self.busqu1)
         for i in range (tameqv):
           self.idd2=i
           self.item2=self.tv2.insert('',i,values=(self.busqu1.iloc[i,1],self.busqu1.iloc[i,2],self.busqu1.iloc[i,3],self.busqu1.iloc[i,4],self.busqu1.iloc[i,5],self.busqu1.iloc[i,6],self.busqu1.iloc[i,7],self.busqu1.iloc[i,8],self.busqu1.iloc[i,9],self.busqu1.iloc[i,10],self.busqu1.iloc[i,11],self.busqu1.iloc[i,14]),iid=self.idd2)
         self.tv2.bind("<<TreeviewSelect>>",self.OnDoubleClick1)
     def OnDoubleClick1(self,event): 
         i=self.tv2.focus(item=0)
         self.ii2=self.tv2.selection()
         self.i22=self.ii2.__str__()
         pp=self.i22.replace('(','')
         pp1=pp.replace(')','')
         pp2=pp1.replace(',','')
         var=pp2.replace("'",'')
         vari2=int(var) 
         self.busqu11=self.busqu1.iloc[vari2]
         #self.busqu11=self.busqu1.iloc[0]
         canvas = Canvas(self.w, width=800, height=390).place(x=0,y=130)
         el9= Entry(self.w, width = 20,textvariable=cann).place(x =85, y =150)
         l9=Label(self.w,text='Cantidad:',font=("arial italic",12)).place(x =10,y=150)
         txt1="select * from componentes"
         dfrep=pd.read_sql(txt1,conexion)
         li=list(dfrep['ubicacion'])
         res = []
         for val in li:
           if val != None :
             res.append(val)
         ena6 = AutocompleteEntry(self.w, width=10, font=('arial italic',10),textvariable=upc, completevalues=res).place(x=90,y=180)
         l10=Label(self.w,text='Ubicación:',font=("arial italic",12)).place(x =10,y=180)
         button = Button(self.w,text = "Ingresar",height =2, width = 10,bg='red',fg='white',font=("arial italic",10), command=self.ingco).place(x =20, y =210)
     def ingco(self):
         canr=cann.get()
         ubic=upc.get()
         eqi=self.busqu11.loc['equipo']
         eqi2=str(eqi).upper()
         c=self.busqu11.loc['componente']
         emm=self.busqu11.loc['empaque']
         d=self.busqu11.loc['descripcion']
         v=self.busqu11.loc['voltaje']
         va=self.busqu11.loc['valor']
         mo=self.busqu11.loc['montaje']
         mp=self.busqu11.loc['mpn']
         pro=self.busqu11.loc['proveedor']
         o_c=self.busqu11.loc['orden de compra']
         cxp=self.busqu11.loc['costo por pieza']
         compo="select * from componentes"
         dfcom2=pd.read_sql(compo,conexion)
         filuc=len(dfcom2)
         cfu=filuc+1
         folcfu=str('COM'+ str(cfu))
         feci= datetime.now()
         bui=("SELECT equipo FROM pedidos WHERE equipo LIKE '%s' "%eqi)
         acbui=pd.read_sql(bui,conexion)
   #dd=act2.loc[0,'ubicaciones']
         conexion.commit()
         buii=("SELECT * FROM Componentes WHERE equipo LIKE '%s' "%eqi)
         acbuii=pd.read_sql(buii,conexion)
         conexion.commit()
         llee=len(acbuii)
         lle=len(acbui)
         inco = "INSERT INTO componentes (fecha,fila,folio,descripcion,componente,empaquetado,voltaje,valor,montaje,[numero de parte],proveedor,cantidad,ubicacion,equipo,[orden de compra],costo) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"
         vain = (feci,cfu,folcfu,d,c,emm,v,va,mo,mp,pro,canr,ubic,eqi2,o_c,cxp)
         cursor.execute(inco, vain)
         conexion.commit()
         if llee>= lle :
           #print("pedido completo")
           pcc='pedido completo'
           pc=("UPDATE equipos SET estatus=? WHERE folio like ?")
           pcv = (pcc,eqi)
           cursor.execute(pc,(pcv))
           conexion.commit()
           l=Label(self.w,text=('pedido completo'+eqi),font=("arial italic",12),background = "white").place(x =300,y=180)
         else:
           l12=Label(self.w,text=('Faltan componentes \n por llegar para el equipo'+eqi),font=("arial italic",12),background = "white").place(x =300,y=180)
           #print("Faltan componentes por llegar para el equipo \n")
        
         # print('je')
    tt=tabla()
root =tk.Tk()
root.config(bg="whitesmoke")
root.geometry("400x400")
root.title("Entradas")
rv = tk.StringVar()
var1 = tk.StringVar()
ven= tk.StringVar()
cli=tk.StringVar()
loc=tk.StringVar()
eeq=tk.StringVar()
mar=tk.StringVar()
mod=tk.StringVar()
nse=tk.StringVar()
dia=tk.StringVar()
come=tk.StringVar()
des=tk.StringVar()
comp=tk.StringVar()
emp=tk.StringVar()
volt=tk.StringVar()
val=tk.StringVar()
mon=tk.StringVar()
prov=tk.StringVar()
cant=tk.IntVar()
cann=tk.IntVar()
ubi=tk.StringVar()
cos=tk.DoubleVar()
mpn=tk.StringVar()
upc=tk.StringVar()
#...................................................
dess=tk.StringVar()
compp=tk.StringVar()
empp=tk.StringVar()
voltt=tk.StringVar()
vall=tk.StringVar()
rvv=tk.StringVar()
mpnn=tk.StringVar()
provv=tk.StringVar()
ubii=tk.StringVar()
cantt=tk.IntVar()
coss=tk.IntVar()
button = Button(root,text = "Equipo",height =4, width = 20,bg='red',fg='white',font=("arial italic",10), command=eq).place(x =120, y = 80)
button2 = Button(root,text = "Componente",height =4, width = 20,bg='gray',fg='white',font=("arial italic",10), command=com).place(x =120, y = 180)
button3 = Button(root,text = "Componente \n sin orden de compra ",height =4, width = 20,bg='gray',fg='white',font=("arial italic",10), command=comso).place(x =120, y = 280)

#txt1="select * from Equipos"
#dfrep=pd.read_sql(txt1,conexion)
#li=list(dfrep['cliente'])
#res = []
#for val in li:
#    if val != None :
#        res.append(val)


#entry = AutocompleteEntry( root, width=30, font=('arial italic', 18), completevalues=res).place(x=40,y=20)

 #b=var.get()
 #bus=dfeq[(dfeq['folio'].str.contains(b,case=False))]
 #dfresul=pd.DataFrame(bus)
encoded_string=b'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'
with open("logo3.png", "wb") as new_file:
  new_file.write(base64.decodebytes(encoded_string))
#path=resource_path0("logo3.png")
img1 = PhotoImage(file='logo3.png')
img = Label(root, image=img1)
img.place(x=140, y=10)

root.mainloop()