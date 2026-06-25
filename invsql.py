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
import os
from os import remove
import os.path
import warnings
from docx import Document
import docx
from docx.shared import Cm
from docx.shared import Pt
from docx.enum.style import WD_STYLE_TYPE
warnings.filterwarnings('ignore')
def main():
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
 
 tabla="SELECT [fecha],[fila],[folio],[descripcion],[componente],[empaquetado],[voltaje],[valor],[montaje],[numero de parte],[proveedor],[cantidad],[ubicacion],[equipo],[orden de compra],[costo] FROM Componentes"
 df=pd.read_sql(tabla,conexion)
 #conexion.commit()
 #conexion.close()
  
 tabla1="SELECT [Fila],[folio],[cliente],[locacion],[equipo],[marca],[modelo],[n de serie],[fecha de ingreso],[vendedor],[prioridad],[diagnostico inicial],[fecha de modificacion],[ingeniero],[estatus],[garantia],[comentarios],[fecha de salida],[horas invertidas],[ubicacion],[fecha de diagnostico],[reporte] FROM equipos"
 dfe=pd.read_sql(tabla1,conexion)
 
 tabla2="SELECT [fecha de pedido],[equipo],[componente],[empaque],[descripcion],[voltaje],[valor],[montaje],[mpn],[proveedor],[fecha de llegada],[cantidad],[costo por pieza],[total],[orden de compra],[link],[fila] FROM pedidos"
 dfp=pd.read_sql(tabla2,conexion)
 
 equipo = pd.read_excel('C:\\Users\JANETH LOPEZ\Desktop\Formatos\hoja entradas.xlsx',sheet_name='Hoja1')  
  #('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\hoja entradas.xlsx',sheet_name='Hoja1') 
 #('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\hoja de entrada.xlsx',sheet_name='Hoja1')                                                                                
  # 
 ##3---------------------------    
 excelen=pd.DataFrame(equipo)
 ru='C:\\Users\JANETH LOPEZ\Desktop\Formatos\hoja entradas.xlsx'  
 #'C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\hoja entradas.xlsx'
 #'C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\hoja de entrada.xlsx'                                                         
 #
 ###3------------------------------      
 wb = load_workbook(ru)
 sheet= wb.active
        
 salida = pd.read_excel('C:\\Users\JANETH LOPEZ\Desktop\Formatos\hoja salida.xlsx',sheet_name='Hoja1') 
 #('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\hoja salida.xlsx',sheet_name='Hoja1')
 #('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\hoja de salida.xlsx',sheet_name='Hoja1')                                                                
 #    
 excelsal=pd.DataFrame(salida)
 ru2='C:\\Users\JANETH LOPEZ\Desktop\Formatos\hoja salida.xlsx'
 #'C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\hoja salida.xlsx'
 #'C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\hoja de salida.xlsx'                                                             
 #   
 wb2 = load_workbook(ru2)
 sheet2= wb2.active
 
 
 print ('\n1.Buscar equipo')
 print ('2.Buscar componente')
 print ('3.Equipos mensuales por ingeniero')
 b=input('\n Seleccione una opción:')
 if b == "1":
   print('------------------------------Búsqueda equipo-----------------------------------')
   print('\n 0.Regresar')
   eqb=input('\n Búsqueda de equipo:')
   if eqb =='0':
    return main()
   else: 
    dfe['cliente']==dfe['cliente'].str.lower()
    dfe['equipo']==dfe['equipo'].str.lower()
    bus2= dfe[ (dfe['Fila']== eqb) | (dfe['folio'].str.lower()== eqb.lower()) | (dfe['cliente'].str.contains(eqb,case=False)) |(dfe['locacion'].str.lower()==eqb.lower())| (dfe['equipo'].str.contains(eqb,case=False)) |  (dfe['marca'].str.contains(eqb,case=False))|  (dfe['modelo'].str.contains(eqb,case=False))|  (dfe['n de serie'].str.lower()== eqb.lower())|  (dfe['fecha de ingreso']== eqb)| (dfe['vendedor'].str.contains(eqb.lower()))|  (dfe['prioridad'].str.lower()== eqb.lower()) |  (dfe['ingeniero'].str.lower()== eqb.lower())|  (dfe['garantia']== eqb)| (dfe['estatus'].str.lower()== eqb.lower()) | (dfe['fecha de salida']== eqb) | (dfe['ubicacion'].str.lower()== eqb.lower())]
    dfequipo2=pd.DataFrame(bus2)
    tameq=len(dfequipo2)
    print("Resultados encontrados:",tameq)
    if tameq >= 1 :
     print(tabulate(dfequipo2[['folio','cliente','locacion','equipo','fecha de ingreso','vendedor','prioridad','ingeniero','ubicacion']]))
     deq=int(input('\n Seleccione una opción:'))  
     zeq=dfequipo2.loc[deq]
     print(zeq)
     print('\n 0.Regresar')
     print('1.Cambiar estatus')
     print('2.Asignar ingeniero')
     print('3.Salida')
     print('4.Hoja de equipo')
     print('5.Hoja de salida')
     print('6.Marcar como garantia')
     print('7.Cambiar ubicación')
     print('8.Costos del equipo')
     print('9.Costos pedidos del equipo')
     print('10.Realizar pedidos')
     print('11.Realizar reporte')
     print('12.Etiqueta de equipo')
     print('13.Modificar diagnosticó inicial')
     e2=input('\n Selección:')
     if e2== "1":
      print('\n 0.Regresar')
      print('1.Inventario')
      print('2.Diagnostico')
      print('3.Espera de componentes')
      print('4.Sin reparacion')
      print('5.listo para pruebas')
      estatus=input('\n Selección:')
      if estatus== "1" :
       est='Inventario'
      elif estatus== "2":
       est='Diagnostico'
       fid=int(zeq.loc['Fila'])
       di="UPDATE Equipos SET [fecha de diagnostico]=? WHERE Fila=? "
       nowed = datetime.now()
       vad= (nowed,fid)
       cursor.execute(di,(vad))
       conexion.commit()
      elif estatus== "3":
       est='Espera de componentes'
       horas=int(input('\n Horas invertidas:')) 
       fih=int(zeq.loc['Fila'])
       ho="UPDATE Equipos SET [horas invertidas]=? WHERE Fila=? "
       vaho = (horas,fih)
       cursor.execute(ho,(vaho))
       conexion.commit()
      elif estatus== "4":
       est='Sin reparacion'
      elif estatus== "5":
       est='Listo para pruebas'
      elif estatus== "0":
        return main()
      else:
       print('seleccione una opción valida')
       return main()
      fineq=int(zeq.loc['Fila'])
      acteq="UPDATE Equipos SET estatus=? WHERE Fila=? "
      valeq = (est,fineq)
      cursor.execute(acteq,(valeq))
      acteqfe2="UPDATE Equipos SET [fecha de modificacion]=? WHERE Fila=? "
      noweq2 = datetime.now()
      valeqf2 = (noweq2,fineq)
      cursor.execute(acteqfe2,(valeqf2))
      conexion.commit()
      def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
      op()  
     elif e2=="2":
      inge=input('\n Ingrese el nombre del ingeniero:')
      fineq1=int(zeq.loc['Fila'])
      acteq1="UPDATE Equipos SET ingeniero=? WHERE Fila=? "
      valeq1= (inge,fineq1)
      cursor.execute(acteq1,(valeq1))
      acteqfe="UPDATE Equipos SET [fecha de modificacion]=? WHERE Fila=? "
      noweq1 = datetime.now()
      valeqf = (noweq1,fineq1)
      cursor.execute(acteqfe,(valeqf))
      conexion.commit()
      print('\n¿Equipo saldra a diagnóstico?')
      print('\n1.SI          2.NO')
      d=input('\nSelección:')
      if d== "1":
       print("Equipo en diagnóstico")
       fdi=int(zeq.loc['Fila'])
       di="UPDATE Equipos SET [fecha de diagnostico]=? WHERE Fila=? "
       nowed = datetime.now()
       vad= (nowed,fdi)
       cursor.execute(di,(vad))
       conexion.commit()
       acdi="UPDATE equipos SET estatus=? WHERE Fila=? "
       valdi= ('diagnostico',fdi)
       cursor.execute(acdi,(valdi))
       conexion.commit()
       acub="UPDATE equipos SET ubicacion=? WHERE Fila=? "
       valub= ('LAB',fdi)
       cursor.execute(acub,(valub))
       conexion.commit()
       def op():
         print('\n salir------ 0 , menú principal------ 1')
         ex=input('\n seleccione:')
         if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
         elif ex =="1":
               return main() 
         else:   
             print('\nSeleccione un opción valida ')
             return op()
       op()  
      else:
       def op():
         print('\n salir------ 0 , menú principal------ 1')
         ex=input('\n seleccione:')
         if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
         elif ex =="1":
               return main() 
         else:   
             print('\nSeleccione un opción valida ')
             return op()
       op()  
     elif e2=="3":
      f=int(zeq.loc['Fila'])
      dele="UPDATE equipos SET ubicacion =''  WHERE Fila = ?"
      a="UPDATE equipos SET [fecha de salida]=? WHERE Fila=? "
      no= datetime.now()
      v=(no,f)
      cursor.execute(dele,(f))
      cursor.execute(a,(v))
      conexion.commit()
      print('------------------------------Equipo marcado con fecha de Salida-----------------------------')
      def op():
         print('\n\n\n salir------ 0 , menú principal------ 1')
         ex=input('\n seleccione:')
         if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
         elif ex =="1":
               return main() 
         else:   
             print('\nSeleccione un opción valida ')
             return op()
      op()  
     elif e2=="4":
      vendedor=str(zeq.loc['vendedor'])
      celdave= sheet.cell(row = 5 , column = 2)
      #celdave.value=""
      celdave.value=vendedor
      cliente=str(zeq.loc['cliente'])
      celdacl= sheet.cell(row = 6 , column = 2)
      celdacl.value=cliente
      locacion=str(zeq.loc['locacion'])
      celdaloc= sheet.cell(row = 7 , column = 2)
      celdaloc.value=locacion
      equipoo=str(zeq.loc['equipo'])
      celdaequ= sheet.cell(row = 8 , column = 2)
      celdaequ.value=equipoo
      marca=str(zeq.loc['marca'])
      celdamar= sheet.cell(row = 9 , column = 2)
      celdamar.value=marca
      modelo=str(zeq.loc['modelo'])
      celdamod= sheet.cell(row = 10 , column = 2)
      celdamod.value=modelo
      serie=str(zeq.loc['n de serie'])
      celdaser= sheet.cell(row = 11 , column = 2)
      celdaser.value=serie
      prioridad=str(zeq.loc['prioridad'])
      celdapri= sheet.cell(row = 3 , column = 12)
      celdapri.value=prioridad
      diagnostico=str(zeq.loc['diagnostico inicial'])
      celdadig= sheet.cell(row = 8 , column = 8)
      celdadig.value=diagnostico
      fechai=str(zeq.loc['fecha de ingreso'])
      celdafec= sheet.cell(row = 5 , column = 13)
      celdafec.value=fechai
      folii=str(zeq.loc['folio'])
      celdafol= sheet.cell(row = 4 , column = 13)
      celdafol.value=folii
      feceg=str(zeq.loc['fecha de salida'])
      celdafece= sheet.cell(row = 6 , column = 13)
      celdafece.value=feceg
      ingeniero=str(zeq.loc['ingeniero'])
      celdainge= sheet.cell(row = 26 , column = 4)
      celdainge.value=ingeniero
      for t in range(15,25,1):
       celdm1=sheet.cell(row =t  , column = 1)
       celdm1.value=""
       celdm2=sheet.cell(row = t , column = 2)
       celdm2.value=""
       celdm3=sheet.cell(row=t , column = 6)
       celdm3.value=""
      
      iee2=str(zeq.loc['folio'])
      icxe=df[(df['equipo'].str.lower()==iee2.lower())]
      idcxe=pd.DataFrame(icxe)
      tc=len(idcxe)
      for i in range(tc):
       des=idcxe.iloc[i,9]
       caf=idcxe.iloc[i,11]
       pro=idcxe.iloc[i,10]
       i2=15+i
       celdamate= sheet.cell(row = i2 , column = 2)
       celdamate.value=des
       celdacf= sheet.cell(row = i2 , column = 1)
       celdacf.value=caf
       celdpro= sheet.cell(row = i2 , column = 6)
       celdpro.value=pro
      wb.save(ru)
      #os.startfile('C:\\Users\GigaI\OneDrive\Desktop\Formatos\hoja entradas.xlsx', "print")----------------------------------------------
      #('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\hoja de entrada.xlsx',"print") ----------------------------------------
      #
      print('\n =) ')
      def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
      op()  
     elif e2=="5":
      sali=str(zeq.loc['fecha de salida'])
      if sali== "NaT":
       print('\nGenere la salida del equipo----El equipo no cuenta con salida-------\n\n\n ')
       return main()  
      if  sali=="1900-01-01":
       print('\nGenere la salida del equipo----El equipo no cuenta con salida------- ')
       return main()  
      else:
       vendedor1=str(zeq.loc['vendedor'])
       celdave1= sheet2.cell(row = 5 , column = 2)
       celdave1.value=vendedor1
       celdave1g= sheet2.cell(row = 24 , column = 2)
       celdave1g.value=vendedor1

       cliente1=str(zeq.loc['cliente'])
       celdacl1= sheet2.cell(row = 6 , column = 2)
       celdacl1.value=cliente1
       celdacl1g= sheet2.cell(row = 25 , column = 2)
       celdacl1g.value=cliente1

       locacion1=str(zeq.loc['locacion'])
       celdaloc1= sheet2.cell(row = 7 , column = 2)
       celdaloc1.value=locacion1
       celdaloc1g= sheet2.cell(row = 26 , column = 2)
       celdaloc1g.value=locacion1

       equipoo1=str(zeq.loc['equipo'])
       celdaequ1= sheet2.cell(row = 8 , column = 2)
       celdaequ1.value=equipoo1
       celdaequ1g= sheet2.cell(row = 27 , column = 2)
       celdaequ1g.value=equipoo1

       marca1=str(zeq.loc['marca'])
       celdamar1= sheet2.cell(row = 9 , column = 2)
       celdamar1.value=marca1
       celdamar1g= sheet2.cell(row = 28 , column = 2)
       celdamar1g.value=marca1

       modelo1=str(zeq.loc['modelo'])
       celdamod1= sheet2.cell(row = 10 , column = 2)
       celdamod1.value=modelo1
       celdamod1g= sheet2.cell(row = 29 , column = 2)
       celdamod1g.value=modelo1

       serie1=str(zeq.loc['n de serie'])
       celdaser1= sheet2.cell(row = 11 , column = 2)
       celdaser1.value=serie1
       celdaser1g= sheet2.cell(row = 30 , column = 2)
       celdaser1g.value=serie1

       folii1=str(zeq.loc['folio'])
       celdafol1= sheet2.cell(row = 4 , column = 13)
       celdafol1.value=folii1
       celdafol1g= sheet2.cell(row = 23 , column = 13)
       celdafol1g.value=folii1

       fechai1=str(zeq.loc['fecha de ingreso'])
       celdafec1= sheet2.cell(row = 5 , column = 13)
       celdafec1.value=fechai1
       celdafec1g= sheet2.cell(row = 24 , column = 13)
       celdafec1g.value=fechai1

       feceg1=str(zeq.loc['fecha de salida'])
       celdafece1= sheet2.cell(row = 6 , column = 13)
       celdafece1.value=feceg1
       celdafece1g= sheet2.cell(row = 25 , column = 13)
       celdafece1g.value=feceg1

       estt=str(zeq.loc['estatus'])
       celdaest= sheet2.cell(row = 8 , column = 8)
       celdaest.value=estt
       celdaestg= sheet2.cell(row = 27 , column = 8)
       celdaestg.value=estt
       wb2.save(ru2)
       #os.startfile('C:\\Users\GigaI\OneDrive\Desktop\Formatos\hoja salida.xlsx', "print")-------------------------------------------------------
       #('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\hoja de salida.xlsx',"print")                                                    
       #
       print('xD')

      def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
      op()  
     elif e2=="6":
      print('\nMarcado como garantía')
      figar=int(zeq.loc['fila'])
      gar="UPDATE Equipos SET garantia=? WHERE Fila=? "
      nowgar = datetime.now()
      valegar = (nowgar,figar)
      cursor.execute(gar,(valegar))
      conexion.commit()
      def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
      op() 
     elif e2=="7":
      ubicaci=input('\nNueva ubicación:')
      fig1=int(zeq.loc['Fila'])
      u1="UPDATE Equipos SET ubicacion=? WHERE Fila=? "
      #nowu1 = datetime.now()
      valeu1 = (ubicaci,fig1)
      cursor.execute(u1,(valeu1))
      conexion.commit()
      def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
      op()  
     elif e2=="9":
       ee2=str(zeq.loc['folio'])
       cxe2=dfp[(dfp['equipo'].str.lower()==ee2.lower())]
       dcxe2=pd.DataFrame(cxe2)
       tcxe2=len(dcxe2)
       print("Componentes del equipo:",tcxe2)
       print(tabulate(dcxe2[['componente','descripcion','mpn','proveedor','fecha de llegada','costo por pieza','total','orden de compra']]))
       total=dcxe2['total']
       t1=total.sum()
       totaliv=(t1*.16)+t1
       totalivg=(totaliv*.30)+totaliv
       print('\n TOTAL DE MATERIAL-------------',t1,'$')
       print(' TOTAL DE MATERIAL CON IVA--------',totaliv,'$')
       print(' TOTAL DE MATERIAL 30%-----------',totalivg,'$')
       def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
       op()  
     elif e2=="8":
       ee2=str(zeq.loc['folio'])
       cxe=df[(df['equipo'].str.lower()==ee2.lower())]
       dcxe=pd.DataFrame(cxe)
       tcxe=len(dcxe)
       print("Componentes del equipo:",tcxe)
       print(tabulate(dcxe[['folio','descripcion','componente','numero de parte','proveedor','cantidad','equipo','orden de compra','costo']]))
       total=dcxe['costo']*dcxe['cantidad']
       ho=zeq.loc['horas invertidas']
       t1=total.sum()
       totaliv=(t1*.16)+t1
       totalivg=(totaliv*.30)+totaliv
       print('\n TOTAL DE MATERIAL-------------',t1,'$')
       print(' TOTAL DE MATERIAL CON IVA--------',totaliv,'$')
       print(' TOTAL DE MATERIAL 30%-----------',totalivg,'$')
       print(' HORAS INVERTIDAS-----------',ho,'horas')
       def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
       op()  
     elif e2=="10":
       print('INGRESÓ DE COMPONENTES')
       eq=zeq.loc['folio']
       ing=int(input('\n Cantidad de componentes a ingresar:'))
       f=0
       while f < ing:
        dfp2=pd.read_sql(tabla2,conexion)
        t2=len(dfp2)
        tf=t2+1
        fe = datetime.now()
        co=input('Componente:')
        em=input('Empaque:')
        de=input('Descripcion:')
        vol=input('Voltaje:')
        valo=input('Valor:')
        mp=input('MPN:')
        mon=input('Montaje:')
        prov=input('Proveedor:')
        ct=input('Cantidad:')
        li=input('Link:')
        colu=['componente','empaque','descripcion','voltaje','valor','mpn','montaje','proveedor','cantidad','link']
        tabli=[[co,em,de,vol,valo,mp,mon,prov,ct,li]]
        dfped= pd.DataFrame(tabli, columns=colu)
        print(tabulate(dfped))
        pregunta=input('\n Realizar pedido   1.SI  0.NO:')
        if pregunta=='1':
         insertar = "INSERT INTO pedidos ([fecha de pedido],equipo,componente,empaque,descripcion,voltaje,valor,montaje,mpn,proveedor,cantidad,link,fila) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)"
         valuado = (fe,eq,co,em,de,vol,valo,mon,mp,prov,ct,li,tf)
         cursor.execute(insertar, valuado)
         conexion.commit()
         f=f+1 
         if f==ing:
          def op():
            print('\n salir------ 0 , menú principal------ 1')
            ex=input('\n seleccione:')
            if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
            elif ex =="1":
               return main() 
            else:   
             print('\nSeleccione un opción valida ')
             return op()
          op()    
        elif pregunta=='0':
         f=f
        else:
          return main()   
     elif e2 =="0":
      return main()
     elif e2 =="11":
      foli=str(zeq.loc['folio'])
      repor=str(zeq.loc['reporte'])
      diaini=str(zeq.loc['diagnostico inicial'])
      #doc.open()
      #archivo=open('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\Reporte.docx','w')
      #archivo.readlines()
      #archivo.remove()
       #f.truncate(0)
      #remove('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\Reporte.docx') 
      #with open('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\Reporte.docx', "a+") as docu:
       #docu.close()
      
      doc= Document()#'C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\Reporte.docx')
      #doc = docx.Document('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\Reporte.docx')
      #rudoc ='C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\Reporte.docx'
      len(doc.paragraphs)
      #doc.add_picture('C:\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\gigai.png', width=Cm(5))                                         #('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\gigai.png', width=Cm (5))
      #---------------------------           
      p = doc.add_paragraph()
      p.size=Pt(36)
      p.add_run('REPORTE EQUIPO'+" "+ foli).bold=True
      p2 = doc.add_paragraph('\n Diagnosticó inicial')
      p2.size=Pt(20)
      p1 = doc.add_paragraph(diaini)
      p1.size=Pt(12)
      repor2=repor.replace('|','\n')
      p3.size=Pt(12)
      p3 = doc.add_paragraph(repor2)
      doc.save("reporte.docx")#rudoc)
     elif e2=="12":
      ven=str(zeq.loc['vendedor'])
      folnu=str(zeq.loc['folio'])
      noweq=str(zeq.loc['fecha de ingreso'])
      #et=open('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\etiqueta.txt','w')#--------------------------------------
      #('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\etiqueta.txt','w') 
      #
      #et.write(folnu +','+ ven + ',' +str(noweq))
     # et.close()
      #os.startfile('C:\\Users\Recep\OneDrive\Escritorio\FANY\Formatos\etiqueta.lbx', "print")#-----------------------------
      #('C:\\Users\Electrónica\Desktop\Arcpython\FANY\Formatos\etiqueta.lbx',"print")
      #
      def op():
                 print('\n salir------ 0 , menú principal------ 1')
                 ex=input('\n seleccione:')
                 if ex== "0" :
                  print('\n------------- ADIÓS----------------- =(')
                  conexion.close()
                  sys.exit()
                 elif ex =="1":
                   return main() 
                 else:   
                   print('\nSeleccione un opción valida ')
                   return op()
      op() 
     elif e2=="13":
      ddi=input('\n Diagnosticó inicial:')
      f1=int(zeq.loc['Fila'])
      dim="UPDATE equipos SET [diagnostico inicial] =? WHERE Fila = ?"
      v1=(ddi,f1)
      cursor.execute(dim,v1)
      conexion.commit()
      def op():
                 print('\n salir------ 0 , menú principal------ 1')
                 ex=input('\n seleccione:')
                 if ex== "0" :
                  print('\n------------- ADIÓS----------------- =(')
                  conexion.close()
                  sys.exit()
                 elif ex =="1":
                   return main() 
                 else:   
                   print('\nSeleccione un opción valida ')
                   return op()
      op() 
     else:
      print('seleccione una opción valida')
      return main()
    else:
     print('\n No se encontraron coincidencias\n')
     return main()
 elif b== "2":
   def buscador():
     print('\n -----------------------------Inventario--------------------------------------')
     print('\n 0.Regresar')
     print('\n 1.inventario por equipo')
     a=input('\n Búsqueda:').lower()
    
     if a == "0":
        return main()
     elif a=='1':
       print('\n -----------------------------busqueda por equipo--------------------------------------') 
       folio=input('\n Búsqueda:').lower()
       bus1= df[ (df['equipo'].str.lower()== folio)]
       dbu=pd.DataFrame(bus1)
       print(tabulate(bus1))
       print('1-Salida completa')
       print('2-Salida parcial')
       sel=input('\n Selección:')
       if sel=='1':
        #zbu=dbu.loc['mpn'] 
        #print(zbu) 
        acc="UPDATE componentes SET cantidad=? WHERE equipo=? "
        valc = (0,folio)
        cursor.execute(acc,(valc))
        conexion.commit()
        acc1="UPDATE Equipos SET estatus=? WHERE folio=? "
        valc1 = ('refaccionamiento',folio)
        cursor.execute(acc1,(valc1))
        conexion.commit()
       elif sel=='2':   
        #bus11= df[ (df['equipo'].str.lower()== folio)]
        t=len(dbu)
        for i in range(t):
         bus12= dbu.iloc[i]
         bus13=bus12.loc['numero de parte']
         busca=bus12.loc['cantidad']
         #print(bus13)
         bus14= dfp[(dfp['equipo'].str.lower()== folio)&(dfp['mpn'].str.lower()== bus13)]
         bus14d=pd.DataFrame(bus14)
         bus15=bus14d.iloc[0]
         bus16=bus15.loc['cantidad']
         if bus16>busca:
          print('Equipo'+ folio + 'con mpn:'+bus13+'no cuenta con componentes suficientes para su salida')
          print('seleccione el componente de manera individiual y seleccione salida parcial')
         else:
          res=busca-bus16 
          aup="UPDATE componentes SET cantidad=? WHERE equipo=? AND [numero de parte]=? "
          valup = (res,folio,bus13)
          cursor.execute(aup,(valup))
          conexion.commit() 
          ac2="UPDATE Equipos SET estatus=? WHERE folio=? "
          valc2 = ('refaccionamiento',folio)
          cursor.execute(ac2,(valc2))
          conexion.commit()
        # print(res)
        #comparison_column = np.where(dfp["equipo"] == df["equipo"])
        #print(comparison_column)
       else:
         print("Resultados encontra")
         #zbu=dbu.loc[c]   
     else:
      
        df['componente']=df['componente'].str.lower()
        df['numero de parte']=df['numero de parte'].str.lower()
        #a.lower()
        bus= df[ (df['fecha']== a) | (df['folio'].str.lower()== a.lower()) | (df['componente'].str.contains(a,case=False)) |(df['empaquetado'].str.contains(a,case=False))| (df['voltaje'].str.contains(a,case=False)) |  (df['valor'].str.lower()== a.lower())|  (df['montaje'].str.lower()== a.lower())|  (df['numero de parte'].str.contains(a,case=False))|  (df['proveedor'].str.lower()== a.lower())| (df['ubicacion'].str.lower()==a)|  (df['equipo'].str.lower()== a.lower())]
        df2=pd.DataFrame(bus)
        #print(a)
        #buuuu= df[(df['ubicacion'].str.lower()=="%s"%a)]
        #print(buuuu)
        tam=len(df2)
        print("Resultados encontrados:",tam)
        if tam >= 1 :
           print(tabulate(df2[['folio','componente','empaquetado','voltaje','valor','montaje','numero de parte','ubicacion','equipo']]))
           print ('regresar.....0')
           c=int(input('\n Seleccione una opción:'))  
           if c==0:
             return buscador ()
           else:
            z=df2.loc[c]
            print(z) 
            print('\n 0.Regresar')
            print('1.Salida parcial')
            print('2.Salida completa')
            print('3.Cambiar de ubicación')
            print('4.Cambiar la cantidad')
            print('5.Asignar Equipo')
            e=input('\n Selección:')
           if e == "0":
             return main()
           elif e == "1":
             can1=int(input('\nCantidad que saldra:'))
             can=int(z.loc['cantidad'])
             equi=z.loc['equipo']
             #can=int(df2.iloc[d,11])
             canf=can-can1
             finv=int(z.loc['fila'])
             #finv=int(df2.iloc[d,1])
             act="UPDATE componentes SET cantidad=? WHERE fila=? "
             val = (canf,finv)
             cursor.execute(act,(val))
             now = datetime.now()
             act2="UPDATE componentes SET fecha=? WHERE fila=? "
             val2 = (now,finv)
             cursor.execute(act2,(val2))
             conexion.commit()
             #conexion.close()
             ee=("SELECT equipo FROM Componentes WHERE fila='%s' "%finv)
             ee1=pd.read_sql(ee,conexion)
             conexion.commit()
             if equi=="inventario":
               print('\n Salida de componente')
               def op():
                 print('\n salir------ 0 , menú principal------ 1')
                 ex=input('\n seleccione:')
                 if ex== "0" :
                  print('\n------------- ADIÓS----------------- =(')
                  conexion.close()
                  sys.exit()
                 elif ex =="1":
                   return main() 
                 else:   
                   print('\nSeleccione un opción valida ')
                   return op()
               op() 
             else:
              print('¿Componente saldra para el equipo '+ equi +'?')
              print('1.SI........2.NO')
              coeq=input('\n seleccion:')
              if coeq=='1':
               aaaa="UPDATE componentes SET equipo=? WHERE fila=? "
               vvv = ('inventario',finv)
               cursor.execute(aaaa,(vvv))
               conexion.commit()
             #conexion.close() 
               print('\n Salida de componente')
               def op():
                 print('\n salir------ 0 , menú principal------ 1')
                 ex=input('\n seleccione:')
                 if ex== "0" :
                  print('\n------------- ADIÓS----------------- =(')
                  conexion.close()
                  sys.exit()
                 elif ex =="1":
                   return main() 
                 else:   
                   print('\nSeleccione un opción valida ')
                   return op()
               op()  
              else:
               print('\n Salida de componente')
               def op():
                 print('\n salir------ 0 , menú principal------ 1')
                 ex=input('\n seleccione:')
                 if ex== "0" :
                  print('\n------------- ADIÓS----------------- =(')
                  conexion.close()
                  sys.exit()
                 elif ex =="1":
                   return main() 
                 else:   
                   print('\nSeleccione un opción valida ')
                   return op()
               op()  
           elif e == "2":
             gg=z.loc['equipo']
             if gg=='inventario': 
              finv2=int(z.loc['fila'])
              #finv2=int(df2.iloc[d,1])
              act3="UPDATE Componentes SET cantidad=? WHERE fila=? "
              val3 = (0,finv2)
              cursor.execute(act3,(val3))
              now1 = datetime.now()
              act4="UPDATE Componentes SET fecha=? WHERE fila=? "
              val4 = (now1,finv2)
              cursor.execute(act4,(val4))
              conexion.commit() 
              def op():
                print('\n salir------ 0 , menú principal------ 1')
                ex=input('\n seleccione:')
                if ex== "0" :
                 print('\n------------- ADIÓS----------------- =(')
                 conexion.close()
                 sys.exit()
                elif ex =="1":
                 return main() 
                else:   
                 print('\nSeleccione un opción valida ')
                 return op()
              op() 
             else:
              finvv=int(z.loc['fila'])
              #finv2=int(df2.iloc[d,1])
              act3="UPDATE Componentes SET cantidad=? WHERE fila=? "
              val3 = (0,finvv)
              cursor.execute(act3,(val3))
              now1 = datetime.now()
              act4="UPDATE Componentes SET fecha=? WHERE fila=? "
              val4 = (now1,finvv)
              cursor.execute(act4,(val4))
              conexion.commit()
              #conexion.close()
              eq_c=z.loc['equipo']
              eqb_1c=("SELECT * FROM Componentes WHERE equipo LIKE '%s' "%eq_c)
              eq_p=pd.read_sql(eqb_1c,conexion)
              conexion.commit()
              com=eq_p['cantidad']
              sueq=com.sum()
              act40="UPDATE Componentes SET equipo=? WHERE fila=? "
              val40 = ('inventario',finvv)
              cursor.execute(act40,(val40))
              conexion.commit()
              #conexion.close()
              sueqbu=df[ (df['folio']== eq_c)]
              tamsu=len(sueqbu)
              if tamsu==0:
               uest="UPDATE Equipos SET estatus=? WHERE folio LIKE ? "
               vuest = ('refaccionamiento',eq_c)
               cursor.execute(uest,(vuest))
               conexion.commit()
               def op():
                print('\n salir------ 0 , menú principal------ 1')
                ex=input('\n seleccione:')
                if ex== "0" :
                 print('\n------------- ADIÓS----------------- =(')
                 conexion.close()
                 sys.exit()
                elif ex =="1":
                 return main() 
                else:   
                 print('\nSeleccione un opción valida ')
                return op()
               op()   
              else:
               print('\n Salida completa')
              def op():
               print('\n salir------ 0 , menú principal------ 1')
               ex=input('\n seleccione:')
               if ex== "0" :
                print('\n------------- ADIÓS----------------- =(')
                conexion.close()
                sys.exit()
               elif ex =="1":
                return main() 
               else:   
                print('\nSeleccione un opción valida ')
               return op()
              op()  
           elif e == "3":
             ubi=str(input('\nNueva ubicación:'))
             finv3=int(z.loc['fila'])
             #finv3=int(df2.iloc[d,1])
             act5="UPDATE componentes SET ubicacion=? WHERE fila=? "
             val5 = (ubi,finv3)
             cursor.execute(act5,(val5))
             now2 = datetime.now()
             act6="UPDATE componentes SET fecha=? WHERE fila=? "
             val6 = (now2,finv3)
             cursor.execute(act6,(val6))
             conexion.commit()
             #conexion.close()
             print('\n Ubicación guardada')
             def op():
              print('\n salir------ 0 , menú principal------ 1')
              ex=input('\n seleccione:')
              if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
              elif ex =="1":
               return main() 
              else:   
               print('\nSeleccione un opción valida ')
               return op()
             op()  
           elif e == "4":
             ncan=int(input('\nNueva cantidad:'))
             finv4=int(z.loc['fila'])
             #finv4=int(df2.iloc[d,1])
             act7="UPDATE componentes SET cantidad=? WHERE fila=? "
             val7 = (ncan,finv4)
             cursor.execute(act7,(val7))
             now3 = datetime.now()
             act8="UPDATE componentes SET fecha=? WHERE fila=? "
             val8 = (now3,finv4)
             cursor.execute(act8,(val8))
             conexion.commit()
             print('\n Cantidad cambiada ')
             def op():
              print('\n salir------ 0 , menú principal------ 1')
              ex=input('\n seleccione:')
              if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
              elif ex =="1":
               return main() 
              else:   
               print('\nSeleccione un opción valida ')
               return op()
             op()   
           elif e=="5":
            fiii=int(z.loc['fila'])
            e55=input('\nIngresé a que equipo lo asignara :')
            e55=e55.upper()
            act8="UPDATE componentes SET equipo=? WHERE fila=? "
            val8 = (e55,fiii)
            cursor.execute(act8,(val8))
            conexion.commit()  
            def op():
              print('\n salir------ 0 , menú principal------ 1')
              ex=input('\n seleccione:')
              if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
              elif ex =="1":
               return main() 
              else:   
               print('\nSeleccione un opción valida ')
               return op()
            op()   
           else:
            print('Seleccione una opción valida')
            return main()
        else :
           print('\n No se encontraron coincidencias\n')
           return main() 
   buscador()      
 elif b== "3":
   def mess():
    nomb=input('\n Nombre del ingeniero:')
    mes=input(' mes:').lower()
    if mes=='enero':
       nm='1'
    elif mes=='febrero':
       nm='2'
    elif mes=='marzo':
       nm='3'
    elif mes=='abril':
       nm='4'
    elif mes=='mayo':
       nm='5'
    elif mes=='junio':
       nm='6'
    elif mes=='julio':
       nm='7'
    elif mes=='agosto':
       nm='8'
    elif mes=='septiembre':
       nm='9'
    elif mes=='octubre':
       nm='10'
    elif mes=='noviembre':
       nm='11'
    elif mes=='diciembre':
       nm='12'
    else:
       print('MES INCORRECTO')
       return mess()
    busqueda= dfe[ (dfe['fecha de diagnostico'].dt.strftime('%m')==nm) & (dfe['ingeniero'].str.lower()== nomb.lower())]
    soo=pd.DataFrame(busqueda)
    print(tabulate(busqueda[['folio','cliente','locacion','equipo','fecha de ingreso','vendedor','prioridad','ingeniero','ubicacion']]))
    def op():
        print('\n salir------ 0 , menú principal------ 1')
        ex=input('\n seleccione:')
        if ex== "0" :
               print('\n------------- ADIÓS----------------- =(')
               conexion.close()
               sys.exit()
        elif ex =="1":
               return main() 
        else:   
             print('\nSeleccione un opción valida ')
             return op()
    op() 
   mess() 
 else:
   print('\n seleccione una opción valida\n')
   return main()

main()

