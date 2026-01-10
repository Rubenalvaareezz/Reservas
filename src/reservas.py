import csv
from typing import NamedTuple, List
from datetime import date, datetime
Reserva = NamedTuple("Reserva",
            [("nombre", str),
            ("dni", str),
            ("fecha_entrada", date),
            ("fecha_salida", date),
            ("tipo_habitacion", str),
            ("num_personas", int),
            ("precio_noche", float),
            ("servicios_adicionales", List[str])
            ])

def lee_reservas(ruta_fichero: str) -> List[Reserva]:
    with open(ruta_fichero,encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)
        res = []
        for nombre, dni, fecha_entrada, fecha_salida, tipo_habitacion, num_personas, precio_noche, servicios_adicionales in lector:
            fecha_entrada = datetime.strptime(fecha_entrada, "%Y-%m-%d").date()
            fecha_salida = datetime.strptime(fecha_salida, "%Y-%m-%d").date()
            num_personas = int(num_personas)
            precio_noche = float(precio_noche)
            servicios_adicionales = parsea_servicio(servicios_adicionales)
            tupla = Reserva(nombre, dni, fecha_entrada, fecha_salida, tipo_habitacion, num_personas, precio_noche, servicios_adicionales)
            res.append(tupla)
    return res
            

def parsea_servicio(servicio_adicionales:str)->list[str]:
    servicos = servicio_adicionales.split(",")
    return servicos


#Ejercicio 2

        