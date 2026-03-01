import serial
import time
import statistics

# CONFIGURACION 
PUERTO = 'COM3'      
BAUDIOS = 9600
MUESTRAS = 10
INTERVALO_MINUTOS = 0 # 0 para la primera secuencia y 2.5 para la segunda.

def capturar_datos():
    datos_crudos = []
    try:
        # comunicación serial
        with serial.Serial(PUERTO, BAUDIOS, timeout=2) as ser:
            print(f"Conectado al puerto {PUERTO}. Iniciando captura...")
            time.sleep(2)  # Pausa para que el Arduino se reinicie al abrir el puerto

            muestras_tomadas = 0
            while muestras_tomadas < MUESTRAS:
                
                linea = ser.readline().decode('utf-8').strip()
                
                if linea:
                    try:
                        temperatura = float(linea)
                        datos_crudos.append(temperatura)
                        print(f"Muestra {muestras_tomadas + 1}: {temperatura} °C")
                        muestras_tomadas += 1
                        
                        # LOgica para la segunda secuencia (intervalos de 2.5 min)
                        if INTERVALO_MINUTOS > 0 and muestras_tomadas < MUESTRAS:
                            segundos_espera = INTERVALO_MINUTOS * 60
                            print(f"Esperando {INTERVALO_MINUTOS} minutos para la siguiente captura...")
                            time.sleep(segundos_espera)
                            # Limpiamos el buffer para no leer datos viejos acumulados
                            ser.reset_input_buffer() 
                            
                    except ValueError:
                        # Si entra basura por el puerto serial SE ignora
                        print(f"Error de comunicación, dato ignorado: {linea}")
                        
    except serial.SerialException as e:
        print(f"Error al abrir el puerto serial: {e}")
        
    return datos_crudos

def limpiar_anomalias(datos):
    """
    Elimina valores anOmalos. Para agua caliente, podemos asumir que
    la temperatura debe estar razonablemente entre 10°C y 100°C.
    """
    datos_limpios = [temp for temp in datos if 10.0 < temp < 100.0]
    anomalos = len(datos) - len(datos_limpios)
    
    if anomalos > 0:
        print(f"\nSe detectaron y eliminaron {anomalos} valores anómalos.")
    else:
        print("\nNo se detectaron valores anómalos.")
        
    return datos_limpios

def calcular_estadisticas(datos):
    if len(datos) < 2:
        print("No hay suficientes datos válidos para calcular estadísticas.")
        return

    media = statistics.mean(datos)
    varianza = statistics.variance(datos)  # Varianza muestral
    rango_pico_pico = max(datos) - min(datos)

    print("\n" + "="*30)
    print(" RESULTADOS DEL ANÁLISIS")
    print("="*30)
    print(f"Total de muestras válidas: {len(datos)}")
    print(f"Media:               {media:.2f} °C")
    print(f"Varianza:            {varianza:.4f} °C²")
    print(f"Rango Pico a Pico:   {rango_pico_pico:.2f} °C")
    print("="*30)

if __name__ == "__main__":
    # 1. Captura la temperatura
    datos_recolectados = capturar_datos()
    
    if datos_recolectados:
        # 2. Limpia el ruido o las desconexiones
        datos_filtrados = limpiar_anomalias(datos_recolectados)
        
        # 3. Calcular metricas (Media, Varianza, Rango)
        calcular_estadisticas(datos_filtrados)
        