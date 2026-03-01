import matplotlib.pyplot as plt
import numpy as np

# Datos de la tabla
measurements = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
continuous_temp = [49.25, 49.75, 48.75, 48.75, 48.75, 48.25, 48.50, 48.25, 48.00, 47.75]
interval_temp = [57.75, 55.50, 54.00, 52.25, 50.75, 49.50, 48.25, 46.75, 45.75, 44.75]

# Función para calcular estadísticas
def calcular_estadisticos(datos, nombre):
    media = np.mean(datos)
    varianza = np.var(datos, ddof=1)  # varianza muestral (n-1)
    rango = max(datos) - min(datos)
    
    print(f"\n{'='*60}")
    print(f"ESTADÍSTICOS - {nombre}")
    print(f"{'='*60}")
    print(f"Media:     {media:.4f}")
    print(f"Varianza:  {varianza:.4f}")
    print(f"Rango:     {rango:.4f}")
    print(f"Mínimo:    {min(datos):.4f}")
    print(f"Máximo:    {max(datos):.4f}")
    print(f"{'='*60}")
    
    return media, varianza, rango

# Calcular y mostrar estadísticos
print("\n" + "="*60)
print("ANÁLISIS ESTADÍSTICO DE MEDICIONES DE AGUA CALIENTE")
print("="*60)

media_cont, var_cont, rango_cont = calcular_estadisticos(continuous_temp, 
    "TEMPERATURA CONTINUA")
media_int, var_int, rango_int = calcular_estadisticos(interval_temp, 
    "TEMPERATURA EN INTERVALOS DE 2.5 MIN")

# Crear la gráfica
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Gráfica 1: Temperatura Continua
ax1.plot(measurements, continuous_temp, 'bo-', linewidth=2, markersize=8, label='Datos')
ax1.axhline(y=media_cont, color='r', linestyle='--', linewidth=2, label=f'Media: {media_cont:.2f}')
ax1.fill_between(measurements, min(continuous_temp), max(continuous_temp), 
                 alpha=0.1, color='blue', label=f'Rango: {rango_cont:.2f}')
ax1.set_xlabel('Medición', fontsize=11)
ax1.set_ylabel('Temperatura (°C)', fontsize=11)
ax1.set_title('Temperatura Continua del Agua', fontsize=13, fontweight='bold')
ax1.legend(fontsize=9)
ax1.grid(True, alpha=0.3)
ax1.set_xticks(measurements)

# Gráfica 2: Temperatura en Intervalos
ax2.plot(measurements, interval_temp, 'go-', linewidth=2, markersize=8, label='Datos')
ax2.axhline(y=media_int, color='r', linestyle='--', linewidth=2, label=f'Media: {media_int:.2f}')
ax2.fill_between(measurements, min(interval_temp), max(interval_temp), 
                 alpha=0.1, color='green', label=f'Rango: {rango_int:.2f}')
ax2.set_xlabel('Medición', fontsize=11)
ax2.set_ylabel('Temperatura (°C)', fontsize=11)
ax2.set_title('Temperatura en Intervalos de 2.5 min', fontsize=13, fontweight='bold')
ax2.legend(fontsize=9)
ax2.grid(True, alpha=0.3)
ax2.set_xticks(measurements)

plt.suptitle('MEDICIONES DE AGUA CALIENTE', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.show()

# Gráfica comparativa adicional
plt.figure(figsize=(10, 6))
plt.plot(measurements, continuous_temp, 'bo-', linewidth=2, markersize=8, label='Continua')
plt.plot(measurements, interval_temp, 'gs-', linewidth=2, markersize=8, label='Intervalos 2.5 min')
plt.xlabel('Medición', fontsize=11)
plt.ylabel('Temperatura (°C)', fontsize=11)
plt.title('Comparación de Métodos de Medición', fontsize=13, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.xticks(measurements)
plt.tight_layout()
plt.show()

# Tabla resumen
print("\n" + "="*60)
print("TABLA RESUMEN DE ESTADÍSTICOS")
print("="*60)
print(f"{'Estadístico':<15} {'Temp. Continua':<20} {'Temp. Intervalos':<20}")
print("-"*60)
print(f"{'Media':<15} {media_cont:<20.4f} {media_int:<20.4f}")
print(f"{'Varianza':<15} {var_cont:<20.4f} {var_int:<20.4f}")
print(f"{'Rango':<15} {rango_cont:<20.4f} {rango_int:<20.4f}")
print(f"{'Desv. Estándar':<15} {np.sqrt(var_cont):<20.4f} {np.sqrt(var_int):<20.4f}")
print("="*60)