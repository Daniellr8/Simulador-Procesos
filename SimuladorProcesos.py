# %%
import time
import random

# Estados del proceso
ESTADO_NUEVO = "Nuevo"
ESTADO_LISTO = "Listo"
ESTADO_EJECUCION = "En ejecución"
ESTADO_TERMINADO = "Terminado"


class Proceso:
    def __init__(self, pid, rafaga):
        self.pid = pid
        self.rafaga = rafaga
        self.estado = ESTADO_NUEVO

    def __str__(self):
        return f"{self.pid} | Rafaga CPU: {self.rafaga} | Estado: {self.estado}"


# Crear procesos aleatorios
def crear_procesos(n):
    procesos = []
    for i in range(n):
        rafaga = random.randint(1, 5)
        procesos.append(Proceso(f"P{i+1}", rafaga))
    return procesos


# Mostrar procesos
def mostrar_procesos(procesos):
    print("\nLista de procesos:")
    for p in procesos:
        print(p)


# FIFO
def fifo(procesos):
    print("\n--- PLANIFICACIÓN FIFO ---")

    cola = procesos.copy()

    for p in cola:

        p.estado = ESTADO_LISTO
        print(f"\n{p.pid} -> {ESTADO_LISTO}")
        time.sleep(1)

        p.estado = ESTADO_EJECUCION
        print(f"{p.pid} -> {ESTADO_EJECUCION} ({p.rafaga}s)")
        time.sleep(p.rafaga)

        p.estado = ESTADO_TERMINADO
        print(f"{p.pid} -> {ESTADO_TERMINADO}")


# SJF
def sjf(procesos):

    print("\n--- PLANIFICACIÓN SJF ---")

    cola = sorted(procesos, key=lambda x: x.rafaga)

    for p in cola:

        p.estado = ESTADO_LISTO
        print(f"\n{p.pid} -> {ESTADO_LISTO}")
        time.sleep(1)

        p.estado = ESTADO_EJECUCION
        print(f"{p.pid} -> {ESTADO_EJECUCION} ({p.rafaga}s)")
        time.sleep(p.rafaga)

        p.estado = ESTADO_TERMINADO
        print(f"{p.pid} -> {ESTADO_TERMINADO}")


def main():

    print("SIMULADOR DE PLANIFICACIÓN DE PROCESOS")

    procesos = crear_procesos(5)

    mostrar_procesos(procesos)

    time.sleep(2)

    fifo(procesos)

    print("\nReiniciando procesos...\n")
    time.sleep(2)

    procesos = crear_procesos(5)

    mostrar_procesos(procesos)

    time.sleep(2)

    sjf(procesos)


main()


