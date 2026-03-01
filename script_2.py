import matplotlib.pyplot as plt
import numpy as np

# Datos de la tabla de agua fría
measurements = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
continuous_temp = [19, 18.75, 18.75, 18.50, 18.50, 19, 19.25, 18.50, 19, 18.75]
interval_temp = [20.75, 19.50, 19.25, 19.25, 19, 19.25, 19, 18.75, 18.75, 19]

# Función para calcular estadísticos
def calcular_estadisticos(datos):
    media = np.mean(datos)
    varianza = np.var(datos, ddof=1)  # varianza muestral (n-1)
    desviacion = np.std(datos, ddof=1)
    rango = max(datos) - min(datos)
    return media, varianza, desviacion, rango

# Calcular estadísticos
media_cont, var_cont, std_cont, rango_cont = calcular_estadisticos(continuous_temp)
media_int, var_int, std_int, rango_int = calcular_estadisticos(interval_temp)

# Mostrar resultados en consola
print("="*70)
print("ANÁLISIS ESTADÍSTICO - MEDICIONES DE AGUA FRÍA")
print("="*70)
print(f"\n{'TEMPERATURA CONTINUA':<40}")
print(f"{'Media:':<20} {media_cont:.4f} °C")
print(f"{'Varianza:':<20} {var_cont:.4f}")
print(f"{'Desviación Estándar:':<20} {std_cont:.4f}")
print(f"{'Rango:':<20} {rango_cont:.4f} °C")
print(f"{'Mínimo:':<20} {min(continuous_temp):.2f} °C")
print(f"{'Máximo:':<20} {max(continuous_temp):.2f} °C")

print(f"\n{'TEMPERATURA EN INTERVALOS (2.5 min)':<40}")
print(f"{'Media:':<20} {media_int:.4f} °C")
print(f"{'Varianza:':<20} {var_int:.4f}")
print(f"{'Desviación Estándar:':<20} {std_int:.4f}")
print(f"{'Rango:':<20} {rango_int:.4f} °C")
print(f"{'Mínimo:':<20} {min(interval_temp):.2f} °C")
print(f"{'Máximo:':<20} {max(interval_temp):.2f} °C")
print("="*70)

# Crear figura con 2 gráficas
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# ============ GRÁFICA 1: Temperatura Continua ============
ax1.plot(measurements, continuous_temp, 'bo-', linewidth=2.5, markersize=8, 
         label='Mediciones', zorder=3)
ax1.axhline(y=media_cont, color='red', linestyle='--', linewidth=2, 
            label=f'Media = {media_cont:.2f}°C', zorder=2)

# Relleno para mostrar el rango
ax1.axhspan(min(continuous_temp), max(continuous_temp), alpha=0.2, color='blue',
            label=f'Rango = {rango_cont:.2f}°C')

# Texto con estadísticos en la gráfica
stats_text = f'Estadísticos:\nVarianza: {var_cont:.4f}\nDesv. Est: {std_cont:.4f}\nRango: {rango_cont:.2f}'
ax1.text(0.02, 0.98, stats_text, transform=ax1.transAxes, fontsize=10,
         verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
         fontfamily='monospace')

ax1.set_xlabel('Número de Medición', fontsize=11, fontweight='bold')
ax1.set_ylabel('Temperatura (°C)', fontsize=11, fontweight='bold')
ax1.set_title('Medición Continua de Agua Fría', fontsize=13, fontweight='bold', pad=15)
ax1.legend(loc='lower left', fontsize=9)
ax1.grid(True, alpha=0.4, linestyle='-', linewidth=0.7)
ax1.set_xticks(measurements)
ax1.set_ylim(18.2, 19.5)

# ============ GRÁFICA 2: Temperatura en Intervalos ============
ax2.plot(measurements, interval_temp, 'gs-', linewidth=2.5, markersize=8, 
         label='Mediciones', zorder=3)
ax2.axhline(y=media_int, color='red', linestyle='--', linewidth=2, 
            label=f'Media = {media_int:.2f}°C', zorder=2)

# Relleno para mostrar el rango
ax2.axhspan(min(interval_temp), max(interval_temp), alpha=0.2, color='green',
            label=f'Rango = {rango_int:.2f}°C')

# Texto con estadísticos en la gráfica
stats_text2 = f'Estadísticos:\nVarianza: {var_int:.4f}\nDesv. Est: {std_int:.4f}\nRango: {rango_int:.2f}'
ax2.text(0.02, 0.98, stats_text2, transform=ax2.transAxes, fontsize=10,
         verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
         fontfamily='monospace')

ax2.set_xlabel('Número de Medición', fontsize=11, fontweight='bold')
ax2.set_ylabel('Temperatura (°C)', fontsize=11, fontweight='bold')
ax2.set_title('Medición en Intervalos de 2.5 min', fontsize=13, fontweight='bold', pad=15)
ax2.legend(loc='upper right', fontsize=9)
ax2.grid(True, alpha=0.4, linestyle='-', linewidth=0.7)
ax2.set_xticks(measurements)
ax2.set_ylim(18.2, 21.2)

plt.suptitle('MEDICIONES DE AGUA FRÍA - ANÁLISIS COMPARATIVO', 
             fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# ============ GRÁFICA 3: Comparativa ============
plt.figure(figsize=(12, 7))
plt.plot(measurements, continuous_temp, 'bo-', linewidth=2.5, markersize=8, 
         label=f'Continua (Var: {var_cont:.4f})')
plt.plot(measurements, interval_temp, 'gs-', linewidth=2.5, markersize=8, 
         label=f'Intervalos 2.5 min (Var: {var_int:.4f})')

plt.xlabel('Número de Medición', fontsize=12, fontweight='bold')
plt.ylabel('Temperatura (°C)', fontsize=12, fontweight='bold')
plt.title('Comparación: Medición Continua vs Intervalos', fontsize=14, fontweight='bold', pad=15)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.4, linestyle='-', linewidth=0.7)
plt.xticks(measurements)
plt.tight_layout()
plt.show()

# ============ GRÁFICA 4: Comparación de Varianzas ============
fig, ax = plt.subplots(figsize=(10, 6))
categorias = ['Continua', 'Intervalos\n2.5 min']
varianzas = [var_cont, var_int]
colores = ['#3498db', '#2ecc71']

bars = ax.bar(categorias, varianzas, color=colores, edgecolor='black', linewidth=1.5, alpha=0.8)

# Agregar valores en las barras
for bar, var in zip(bars, varianzas):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{var:.4f}',
            ha='center', va='bottom', fontsize=12, fontweight='bold')

ax.set_ylabel('Varianza', fontsize=12, fontweight='bold')
ax.set_title('Comparación de Varianzas entre Métodos de Medición', 
             fontsize=14, fontweight='bold', pad=15)
ax.grid(axis='y', alpha=0.4, linestyle='-', linewidth=0.7)
ax.set_ylim(0, max(varianzas) * 1.3)

plt.tight_layout()
plt.show()

# Tabla resumen final
print("\n" + "="*70)
print("TABLA RESUMEN COMPARATIVA")
print("="*70)
print(f"{'Estadístico':<25} {'Continua':<20} {'Intervalos':<20}")
print("-"*70)
print(f"{'Media (°C)':<25} {media_cont:<20.4f} {media_int:<20.4f}")
print(f"{'Varianza':<25} {var_cont:<20.6f} {var_int:<20.6f}")
print(f"{'Desviación Estándar':<25} {std_cont:<20.4f} {std_int:<20.4f}")
print(f"{'Rango (°C)':<25} {rango_cont:<20.4f} {rango_int:<20.4f}")
print(f"{'Coef. Variación (%)':<25} {(std_cont/media_cont)*100:<20.4f} {(std_int/media_int)*100:<20.4f}")
print("="*70)

print(f"\n💡 La varianza de las mediciones en intervalos es {var_int/var_cont:.2f} veces mayor")
print(f"   que la de las mediciones continuas.")
print("="*70)