import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('ejercicio1.csv', skiprows=6)
df.columns = [c.strip() for c in df.columns]
col_umbral = 'umbral_similitud'
col_similitud = '%_similitud_real'
col_ticks = '[step]' if '[step]' in df.columns else 'ticks'

resumen = df.groupby(col_umbral).agg(
    similitud_media=(col_similitud, 'mean'),
    similitud_std=(col_similitud, 'std'),
    ticks_media=(col_ticks, 'mean'),
    ticks_std=(col_ticks, 'std')
).reset_index()

print("=== RESUMEN ESTADÍSTICO EJERCICIO 1 (SCHELLING) ===")
print(resumen.to_string(index=False))

plt.figure(figsize=(8, 5))
plt.errorbar(
    resumen[col_umbral],
    resumen['similitud_media'],
    yerr=resumen['similitud_std'],
    fmt='-o',
    color='#1f77b4',
    ecolor='black',
    capsize=4,
    label='Similitud real promedio (±1 DE)'
)

x_vals = np.linspace(10, 80, 100)
plt.plot(x_vals, x_vals, '--', color='red', label='Referencia y = x (Tolerancia individual)')

plt.title('Modelo de Schelling: Preferencia Individual vs. Segregación Real')
plt.xlabel('Umbral de Similitud Requerido (%)')
plt.ylabel('Similitud Real Promedio Alcanzada (%)')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica1_schelling_similitud.png', dpi=300)
plt.show()

plt.figure(figsize=(8, 5))
plt.errorbar(
    resumen[col_umbral],
    resumen['ticks_media'],
    yerr=resumen['ticks_std'],
    fmt='-s',
    color='#d62728',
    ecolor='black',
    capsize=4,
    label='Ticks de convergencia (±1 DE)'
)

plt.title('Modelo de Schelling: Tiempo de Convergencia por Umbral')
plt.xlabel('Umbral de Similitud Requerido (%)')
plt.ylabel('Ticks Promedio hasta Convergencia (máx. 500)')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica2_schelling_ticks.png', dpi=300)
plt.show()

"""
1. Con un umbral del 30%, ¿que porcentaje de similitud real se alcanza en promedio y 
   por que difiere tanto de la tolerancia individual?
- Respuesta: Aunque cada persona solo pida tener un 30% de vecinos iguales, el mapa 
     termina quedando con un 72% a 76% de similitud real en promedio (mucho mas arriba 
     de lo que cada uno buscaba). Esto pasa por un efecto domino: cuando alguien 
     incomodo se muda, deja a sus antiguos vecinos con menos gente de su mismo grupo, 
     haciendo que ellos tambien se sientan mal y se vayan, mientras que el barrio nuevo 
     se vuelve cada vez mas cerrado. Al final, una preferencia super suave termina 
     generando barrios casi totalmente separados.

2. Segun la segunda grafica, ¿en que valor de umbral el sistema colapsa (tarda 
   significativamente mas o no logra converger en 500 ticks)?
- Respuesta: El tiempo empieza a dispararse cerca del 70% y el sistema colapsa por 
     completo en el umbral del 80%, donde llega a los 500 ticks sin que todos logren 
     acomodarse. Como el mapa esta lleno al 80% y hay dos grupos iguales, pedir que 
     casi todos los vecinos alrededor sean del mismo color es imposible en los bordes 
     donde se cruzan ambos grupos, asi que la gente se queda mudandose sin parar.
"""