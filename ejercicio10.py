import time
import random
import asyncio
import threading
import multiprocessing
urls = [f"https://api.fake.com/recurso/{i}" for i in range(50)]

def descargar(url):
    time.sleep(random.uniform(0.5, 2))
    return f"OK: {url}"

def descargar_threading():
    resultados = []
    def tarea(url):
        resultados.append(descargar(url))
    hilos = [threading.Thread(target=tarea, args=(url,)) for url in urls]
    for h in hilos: h.start()
    for h in hilos: h.join()
    return resultados

async def descargar_async(url):
    await asyncio.sleep(random.uniform(0.5, 2))
    return f"OK: {url}"

async def descargar_asyncio():
    tareas = [descargar_async(url) for url in urls]
    return await asyncio.gather(*tareas)

def descargar_multiproceso():
    with multiprocessing.Pool() as pool:
        return pool.map(descargar, urls)

def main():
    inicio = time.time()
    descargar_threading()
    t1 = time.time() - inicio

    inicio = time.time()
    asyncio.run(descargar_asyncio())
    t2 = time.time() - inicio

    inicio = time.time() 
    descargar_multiproceso() 
    t3 = time.time() - inicio 
 
    tiempos = {"THREADING": t1, "ASYNCIO": t2, "MULTIPROCESSING": t3}
    rapido = min(tiempos, key=tiempos.get)
    lento = max(tiempos, key=tiempos.get)

    print("Tiempo threading:", round(t1,2),"s")
    print("Tiempo asyncio:", round(t2,2),"s")
    print("Tiempo multiprocessing:", round(t3,2),"s")
    print("\nMas rapido:",rapido)
    print("Mas lento:",lento)

if __name__ == "__main__":
    main()
