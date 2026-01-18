import time


# Obtener el tiempo actual
start_time = time.time()


#Hacer algo que tome tiempo
time.sleep(2)


# Calcular el tiempo transcurrido
elapsed_time = time.time() - start_time
print("Tiempo transcurrido:", elapsed_time, "segundos")