
import time
import random
import threading
import asyncio
import multiprocessing


def consulta(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} inició ({tiempo}s)")
    time.sleep(tiempo)
    print(f"{nombre} terminó")


def usar_hilos():
    inicio = time.time()
    hilos = []

    for i in range(3):
        h = threading.Thread(target=consulta, args=(f"Hilo {i+1}",))
        h.start()
        hilos.append(h)

    for h in hilos:
        h.join()

    print("Tiempo total hilos:", time.time() - inicio)

async def consulta_async(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} inició ({tiempo}s)")
    await asyncio.sleep(tiempo)
    print(f"{nombre} terminó")

async def usar_asyncio():
    inicio = time.time()
    await asyncio.gather(
        consulta_async("Async 1"),
        consulta_async("Async 2"),
        consulta_async("Async 3")
    )
    print("Tiempo total asyncio:", time.time() - inicio)


def usar_procesos():
    inicio = time.time()
    procesos = []

    for i in range(3):
        p = multiprocessing.Process(target=consulta, args=(f"Proceso {i+1}",))
        p.start()
        procesos.append(p)

    for p in procesos:
        p.join()

    print("Tiempo total procesos:", time.time() - inicio)


if __name__ == "__main__":
    print("\n--- HILOS ---")
    usar_hilos()

    print("\n--- ASYNCIO ---")
    asyncio.run(usar_asyncio())

    print("\n--- PROCESOS ---")
    usar_procesos()
