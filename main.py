import serial
import csv
import time

# --- Configura a porta serial do Arduino ---
arduino = serial.Serial("COM5", 9600, timeout=1)
time.sleep(2)  # espera o Arduino iniciar

# --- Cria o arquivo CSV ---
with open("dados.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Tempo (s)", "Sensor (valor analógico)"])

    inicio = time.time()
    duracao = 12.00  # tempo de captura em segundos

    while time.time() - inicio < duracao:
        linha = arduino.readline().decode("utf-8").strip()
        if not linha:
            continue  # ignora linhas vazias

        valores = linha.split(",")  # separa por vírgula (novo formato)
        if len(valores) == 2:
            try:
                tempo_val = float(valores[0])
                sensor_val = int(valores[1])
                writer.writerow([tempo_val, sensor_val])
                print(f"Tempo: {tempo_val:.3f} s | Sensor: {sensor_val}")
            except ValueError:
                # ignora linhas com dados inválidos
                continue

arduino.close()
print("✅ Coleta finalizada e salva em 'dados.csv'")

 