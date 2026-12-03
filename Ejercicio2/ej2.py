import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('ejercicio2.csv', skiprows=6)
df.columns = [c.strip() for c in df.columns]

resumen = df.groupby(['p_frenado', 'num_coches', 'densidad']).agg(
    vel_media=('velocidad_promedio', 'mean'),
    vel_std=('velocidad_promedio', 'std'),
    flujo_media=('flujo_vehicular', 'mean'),
    flujo_std=('flujo_vehicular', 'std')
).reset_index()

print("=== RESUMEN ESTADÍSTICO EJERCICIO 2 (TRÁFICO NAGEL-SCHRECKENBERG) ===")
print(resumen.to_string(index=False))


ideal = resumen[resumen['p_frenado'] == 0.0]
real = resumen[resumen['p_frenado'] == 0.3]

plt.figure(figsize=(8, 5))
plt.errorbar(ideal['densidad'], ideal['vel_media'], yerr=ideal['vel_std'],
             fmt='-o', capsize=4, label='p_frenado = 0.0 (Conductores ideales)')
plt.errorbar(real['densidad'], real['vel_media'], yerr=real['vel_std'],
             fmt='-s', capsize=4, label='p_frenado = 0.3 (Conductores reales)')

plt.title('Diagrama Fundamental: Densidad vs. Velocidad Promedio')
plt.xlabel('Densidad Vehicular (coches / celda)')
plt.ylabel('Velocidad Promedio (celdas / tick)')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica1_trafico_velocidad.png', dpi=300)
plt.show()

plt.figure(figsize=(8, 5))
plt.errorbar(ideal['densidad'], ideal['flujo_media'], yerr=ideal['flujo_std'],
             fmt='-o', capsize=4, label='p_frenado = 0.0 (Conductores ideales)')
plt.errorbar(real['densidad'], real['flujo_media'], yerr=real['flujo_std'],
             fmt='-s', capsize=4, label='p_frenado = 0.3 (Conductores reales)')

plt.title('Diagrama Fundamental: Densidad vs. Flujo Vehicular')
plt.xlabel('Densidad Vehicular (coches / celda)')
plt.ylabel('Flujo Vehicular Promedio (densidad × velocidad)')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica2_trafico_flujo.png', dpi=300)
plt.show()

"""

1. Capacidad critica: Segun la grafica de flujo vehicular, ¿en que densidad exacta se 
   alcanza el flujo maximo antes de que el trafico colapse (atasco fantasma)?
- Respuesta: Cuando los conductores son ideales (p_frenado = 0.0), el flujo maximo llega 
     exactamente en densidad = 0.20 (con 20 autos, dando un flujo de 0.83 a 1.00), manteniendo 
     los autos avanzando libremente justo antes de llenar la distancia de seguridad (v_max = 5). 
     En cambio, con conductores reales (p_frenado = 0.3), el punto maximo baja a densidad = 0.10 - 0.20 
     (entre 10 y 20 autos, flujo maximo de 0.47 a 0.65); a partir de ahi empiezan los frenazos 
     en cadena hacia atras (atascos fantasma) y el flujo cae en picada hacia cero.

2. Impacto humano: ¿Como altera el factor de aleatoriedad (p_frenado = 0.3 vs 0.0) la 
   capacidad maxima de la via y la variabilidad entre replicas?
- Respuesta: Meter distraccion o frenado al azar (p_frenado = 0.3) baja la capacidad maxima 
     de la via en casi un 35% a 45% comparado con el caso ideal, hace que el trafico se 
     tranque con muchos menos autos y dispara la variacion entre corridas (las barras de error) 
     en densidades de 0.20 a 0.40, ya que un solo frenazo inesperado puede contagiar a los 
     de atras y trancar todo el anillo.
"""