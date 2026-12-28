import serial
import time

# Ajuste a porta conforme seu sistema
# Linux (Jetson): geralmente /dev/ttyUSB0 ou /dev/ttyACM0
# Windows: COM3, COM4, etc.
PORT = '/dev/ttyACM0'
BAUDRATE = 9600

ser = serial.Serial(PORT, BAUDRATE, timeout=1)

# Espera o Arduino resetar
time.sleep(2)

def send_servo(x1, y1, x2, y2):
    message = f"{x1},{y1},{x2},{y2}\n"
    ser.write(message.encode())
    print(f"Sent: {message.strip()}")

# Exemplo de uso
try:
    while True:
        # Movimento normal
        send_servo(90, 90, 90, 90)
        time.sleep(2)

        send_servo(45, 120, 135, 60)
        time.sleep(2)

except KeyboardInterrupt:
    print("Encerrado")
    ser.close()
