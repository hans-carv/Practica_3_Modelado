import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('eje4.csv', skiprows=6)
df.columns = [c.strip() for c in df.columns]


resumen = df.groupby('tasa_evaporacion').agg(
    comida_media=('comida_recolectada', 'mean'),
    comida_std=('comida_recolectada', 'std'),
    fuente_a_media=('porcentaje_fuente_a', 'mean'),
    fuente_a_std=('porcentaje_fuente_a', 'std')
).reset_index()

resumen['fuente_b_media'] = 100.0 - resumen['fuente_a_media']

print("=== RESUMEN ESTADÍSTICO EJERCICIO 4 (HORMIGAS - ESTIGMERGIA) ===")
print(resumen.to_string(index=False))

plt.figure(figsize=(8, 5))
plt.errorbar(
    resumen['tasa_evaporacion'],
    resumen['comida_media'],
    yerr=resumen['comida_std'],
    fmt='-o',
    color='#2ca02c',
    ecolor='black',
    capsize=4,
    label='Comida recolectada promedio (±1 DE)'
)

plt.title('Forrajeo de Hormigas: Eficiencia según Tasa de Evaporación')
plt.xlabel('Tasa de Evaporación de Feromona')
plt.ylabel('Comida Recolectada en 1000 ticks')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica1_hormigas_comida.png', dpi=300)
plt.show()

x = np.arange(len(resumen['tasa_evaporacion']))
ancho = 0.35

plt.figure(figsize=(9, 5))
plt.bar(x - ancho/2, resumen['fuente_a_media'], width=ancho, color='#17becf', label='Fuente A (Cercana: 12,12)')
plt.bar(x + ancho/2, resumen['fuente_b_media'], width=ancho, color='#ff7f0e', label='Fuente B (Lejana: -20,-20)')

plt.xticks(x, resumen['tasa_evaporacion'])
plt.title('Selección de Ruta Óptima: Explotación Fuente A vs. Fuente B')
plt.xlabel('Tasa de Evaporación de Feromona')
plt.ylabel('Porcentaje de Visitas (%)')
plt.ylim(0, 105)
plt.grid(True, axis='y', linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica2_hormigas_fuentes.png', dpi=300)
plt.show()

"""

1. Evaporacion optima: Segun la primera grafica, ¿que tasa_evaporacion maximiza la 
   recoleccion y por que fallan tanto los valores extremos muy bajos (0.01) como los 
   muy altos (0.50)?
- Respuesta: La recoleccion de comida llega a su punto maximo en tasas intermedias 
     (alrededor de 0.05 a 0.10). Cuando la evaporacion es muy baja (0.01), la feromona 
     se queda pegada demasiado tiempo en el mapa, asi que los caminos viejos o largos 
     hacia la fuente B no se borran nunca y las hormigas se quedan atrapadas dando 
     vueltas en rutas malas. Por el otro lado, cuando la evaporacion es muy alta (0.50), 
     el rastro se borra tan rapido que ninguna otra hormiga alcanza a seguirlo ni 
     reforzarlo, y la colonia termina buscando comida a ciegas como si fuera puro azar.

2. Emergencia del camino mas corto: A partir de la segunda grafica, explique como 
   logra la colonia priorizar la Fuente A sobre la B si ninguna hormiga conoce las 
   coordenadas de las fuentes.
- Respuesta: La colonia logra priorizar la Fuente A sobre la B sin que ninguna hormiga 
     sepa coordenadas gracias a la comunicacion indirecta por feromonas (estigmergia). 
     Como la Fuente A (12,12) esta mucho mas cerca del nido que la B (-20,-20), las 
     hormigas que van a A hacen el viaje de ida y vuelta en menos ticks. Al volver mas 
     rapido, dejan feromona mas seguido antes de que se evapore, haciendo que el camino 
     hacia A huela mucho mas fuerte y termine atrayendo a casi toda la colonia.
"""