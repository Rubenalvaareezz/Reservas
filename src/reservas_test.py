from reservas import *

ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/Reservas/data/CSV de la sesión 2"
#Ejericio 1
lectura = lee_reservas(ruta)
print(f"Se han registrado {len(lectura)} reservas")
print(f"---Las dos primeras---")
for e in lectura[:2]:
    print(e)