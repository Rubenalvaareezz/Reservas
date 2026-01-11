from collections import Counter, defaultdict
import csv
from typing import Dict, NamedTuple, List, Optional, Set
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

meses = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]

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
def total_facturado(reservas: List[Reserva], fecha_ini: Optional[date] = None, fecha_fin: Optional[date] = None) -> float:
    total_fact = 0.0
    for e in reservas:
        # Verificamos si la fecha de entrada cumple los límites (si existen)
        cumple_inicio = (fecha_ini is None or e.fecha_entrada >= fecha_ini)
        cumple_fin = (fecha_fin is None or e.fecha_entrada <= fecha_fin)
        
        if cumple_inicio and cumple_fin:
            # Calculamos la duración y sumamos al total
            dias = (e.fecha_salida - e.fecha_entrada).days
            total_fact += e.precio_noche * dias
            
    return total_fact

#Ejercicio 3
def reservas_mas_largas(reservas:List[Reserva],n:int = 3) -> List[tuple[str, date]]:
    filtrado = []
    for e in reservas:
        duracion = (e.fecha_salida-e.fecha_entrada).days
        filtrado.append((e.nombre,e.fecha_entrada,duracion))
    filtrado = sorted(filtrado, key= lambda t: t[2],reverse= True)[:n]
    return [(x[0],x[1]) for x in filtrado]

#Ejercicio 4
def cliente_mayor_facturacion(reservas: List[Reserva],
servicios: Optional[Set[str]] = None
) -> tuple[str, float]:
    dicc = defaultdict(float)
    for e in reservas:
        if servicios is None or any(i in servicios for i in e.servicios_adicionales):
            total_fact = e.precio_noche*(e.fecha_salida-e.fecha_entrada).days
            dicc[e.dni] += total_fact
    res = []
    for dni, total in dicc.items():
        res.append((dni, total))
    res= max(res, key=lambda t:t[1])
    return res

#Ejercicio 5
def servicios_estrella_por_mes(reservas: List[Reserva],
tipos_habitacion: Optional[Set[str]] = None) -> Dict[str, str]:
    dicc = defaultdict(list)
    for e in reservas:
        if tipos_habitacion == None or e.tipo_habitacion in tipos_habitacion:
            mes = meses[e.fecha_entrada.month-1]
            dicc[mes].extend(e.servicios_adicionales)
    res = dict()
    for mes_elegido, servivcios in dicc.items():
        conteo_servicios = Counter(i for i in servivcios)
        res[mes_elegido] = conteo_servicios.most_common(1)[0][0]
    return res

#Ejercicio 6
def media_dias_entre_reservas(reservas: List[Reserva]) -> float:
    filtrados_fechas = [r.fecha_entrada for r in reservas]
    diferencias = []
    for i in range(len(filtrados_fechas)-1):
        diff = (filtrados_fechas[i+1]-filtrados_fechas[i]).days
        diferencias.append(diff)
    return sum(diferencias)/len(diferencias)

#Ejercicio 7
def cliente_reservas_mas_seguidas(reservas: List[Reserva],
min_reservas: int) -> tuple[str, float]:
        dicc = defaultdict(list)
        for e in reservas:
            dicc[e.dni].append(e.fecha_entrada)
        
        lista = []
        for dni, fecha in dicc.items():
            if len(fecha) >= min_reservas:
                fecha.sort()
                diff = 0.0
                for i in range(len(fecha)-1):
                    diff += (fecha[i+1]-fecha[i]).days
                media = diff/(len(fecha)-1)
                lista.append((dni,media))
        
        return min(lista, key=lambda t:t[1])
            
            
        