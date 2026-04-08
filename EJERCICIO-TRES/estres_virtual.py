import time

contenedor_basura = []

print("--- INICIANDO ESTRÉS DE MEMORIA ---")
print("Observa el Administrador de Tareas > Rendimiento > Memoria")

try:
    contador = 0
    while True:
        bloque = " " * (50 * 1024 * 1024) 
        
        contenedor_basura.append(bloque)
        
        contador += 50
        print(f"Memoria ocupada por el script: ~{contador} MB")
        
        time.sleep(0.5)

except KeyboardInterrupt:
    print("\n--- Limpiando memoria... ---")
    contenedor_basura.clear()
    print("Memoria liberada. El SO recuperará la estabilidad.")
