import time
import tracemalloc

def encontrar_duplicados_lento(lista_ids):
    duplicados = []
# Bucle anidado: Complejidad O(n^2)
    for i in range(len(lista_ids)):
        for j in range(i + 1, len(lista_ids)):
            if lista_ids[i] == lista_ids[j] and lista_ids[i] not in duplicados:
                duplicados.append(lista_ids[i])
    return duplicados

def encontrar_duplicados(lista_ids):
    vistos = set()
    duplicados = set()

    for id in lista_ids:
        if id in vistos:
            duplicados.add(id)
        else:
            vistos.add(id)

    return list(duplicados)

def medir_recursos(funcion, datos):
    tracemalloc.start() # Empieza a monitorizar la RAM
    inicio_tiempo = time.time()
    resultado = funcion(datos)
    fin_tiempo = time.time()
    actual, pico = tracemalloc.get_traced_memory() # Devuelve (actual, máximo)
    tracemalloc.stop()
    print(f"--- Resultados para {funcion.__name__} ---")
    print(f"Tiempo total: {fin_tiempo - inicio_tiempo:.4f} seg")
    print(f"Consumo máximo de RAM: {pico / 10**6:.4f} MB")
    return resultado


###EJECUTAS CODIGO
# Simulación de una lista de IDs de paquetes
datos = list(range(20000)) + [5, 500, 1200, 500]

resultado = medir_recursos(encontrar_duplicados_lento,datos)
resultado2 = medir_recursos(encontrar_duplicados,datos)

print(f"Duplicados encontrados: {resultado}")