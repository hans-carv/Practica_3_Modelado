import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('ejercicio7.csv', skiprows=6)
df.columns = [c.strip() for c in df.columns]

resumen = df.groupby('peso_alineacion').agg(
    pol_media=('polarizacion', 'mean'),
    pol_std=('polarizacion', 'std'),
    vec_media=('vecinos_promedio', 'mean'),
    vec_std=('vecinos_promedio', 'std')
).reset_index()

print("=== RESUMEN ESTADÍSTICO EJERCICIO 7 (FLOCKING - BOIDS) ===")
print(resumen.to_string(index=False))

plt.figure(figsize=(8, 5))
plt.errorbar(
    resumen['peso_alineacion'],
    resumen['pol_media'],
    yerr=resumen['pol_std'],
    fmt='-o',
    color='#9467bd',
    ecolor='black',
    capsize=4,
    label='Polarización promedio (±1 DE)'
)
plt.axhline(0.85, color='red', linestyle='--', label='Umbral sincronización (0.85)')

plt.title('Modelo Boids: Transición de Fase Orden-Desorden')
plt.xlabel('Peso de Alineación')
plt.ylabel('Polarización Global (0 a 1)')
plt.ylim(0, 1.05)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica1_boids_polarizacion.png', dpi=300)
plt.show()

plt.figure(figsize=(8, 5))
plt.errorbar(
    resumen['peso_alineacion'],
    resumen['vec_media'],
    yerr=resumen['vec_std'],
    fmt='-s',
    color='#8c564b',
    ecolor='black',
    capsize=4,
    label='Vecinos promedio en radio de visión (±1 DE)'
)

plt.title('Modelo Boids: Agrupamiento Espacial según Peso de Alineación')
plt.xlabel('Peso de Alineación')
plt.ylabel('Número Promedio de Vecinos Visibles')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('grafica2_boids_vecinos.png', dpi=300)
plt.show()

"""
1. Transicion de fase (Orden-Desorden): Segun la primera grafica, ¿a partir de que 
   valor de peso_alineacion el sistema pasa de un movimiento caotico a una bandada 
   sincronizada (polarizacion > 0.85)?
- Respuesta: El sistema pega un salto brusco entre 0.3 y 0.6, logrando que toda la 
     bandada vuele sincronizada (polarizacion > 0.85, normalmente arriba de 0.90) a 
     partir de peso_alineacion = 0.6 a 1.0. Por debajo de 0.3, las reglas de separarse 
     y juntarse ganan sin que se pongan de acuerdo hacia donde ir, dejando la 
     polarizacion baja y con mucha variacion entre corridas.

2. Tension entre reglas: ¿Que patron espacial emerge cuando peso_cohesion y 
   peso_separacion son altos pero peso_alineacion = 0.0 (ej. remolinos o milling) y 
   como se refleja en ambas metricas?
- Respuesta: Se arma un remolino cerrado en circulo (como un tornado o enjambre 
     compacto dando vueltas alrededor de un mismo centro): la cohesion los jala hacia 
     el medio mientras que la separacion evita que choquen, obligandolos a girar sin 
     parar. En las metricas esto se ve con un valor alto en vecinos_promedio (estan 
     bien apretados en grupo), pero con una polarizacion casi en 0 (sin alineacion 
     global), porque como van en circulo apuntan hacia todos lados al mismo tiempo y 
     se cancelan entre si.
"""