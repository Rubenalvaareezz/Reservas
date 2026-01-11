from reservas import *

ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/Reservas/data/CSV de la sesión 2"
#Ejericio 1
print(f"---------Test de lectura csv---------")
lectura = lee_reservas(ruta)
print(f"Se han registrado {len(lectura)} reservas")
print(f"---Las dos primeras---")
for e in lectura[:2]:
    print(e)
    
#Ejercicio 2
print(f"---------Test de total facturado---------")
fecha_ini = None    
fecha_fin = None
ejercicio = total_facturado(lectura, fecha_ini, fecha_fin)
print(f"En todo el periodo de datos: {ejercicio}")
fecha_ini = date(2022,2,1)
fecha_fin = date(2022,2,28)
ejercicio = total_facturado(lectura, fecha_ini, fecha_fin)
print(f"Desde el 1 de febrero de 2022, hasta el 28 de febrero de 2022 {ejercicio}")
fecha_ini = date(2022,2,1)
fecha_fin = None
ejercicio = total_facturado(lectura, fecha_ini, fecha_fin)
print(f"Desde el 1 de febrero de 2022: {ejercicio}")
fecha_ini = None
fecha_fin = date(2022,2,28)
ejercicio = total_facturado(lectura, fecha_ini, fecha_fin)
print(f"Hasta el 28 de febrero de 2022: {ejercicio}")

#Ejercicio 3
print(f"---------Test de reserva más larga---------")
n= 3
ejercicio3 = reservas_mas_largas(lectura, n)
print(f"Con n= {n}: {ejercicio3}")

#Ejercicio 4
print(f"---------Test de cliente con mayor facturación---------")
ejercicio4 = cliente_mayor_facturacion(lectura,servicios=None)
print(f"Sin filtrar por servicios: {ejercicio4}")
ejercicio4 = cliente_mayor_facturacion(lectura,servicios={"Parking"})
print(f"Con Parking: {ejercicio4}")
ejercicio4 = cliente_mayor_facturacion(lectura,servicios={"Parking","Spa"})
print(f"Con Parking o Spa: {ejercicio4}")

#Ejercicio 5
print(f"---------Test de servicio estrella por mes---------")
ejercicio5 = servicios_estrella_por_mes(lectura,tipos_habitacion=None)
print(f"Todos los tipo de habitacion:")
for e in ejercicio5.items():
    print(e)
ejercicio5 = servicios_estrella_por_mes(lectura,tipos_habitacion={"Familiar","Deluxe"})
print(f"Habitacion Familiar o Deluxe:")
for i in ejercicio5.items():
    print(i)
    
#Ejercicio 6
print(f"---------Test de media dias de reserva---------")
ejercicio6 = media_dias_entre_reservas(lectura)
print(ejercicio6)

#Ejercicio 7
print(f"---------Test de reservas más seguidas---------")
ejercicio7 = cliente_reservas_mas_seguidas(lectura,min_reservas=5)
print(ejercicio7)
    
