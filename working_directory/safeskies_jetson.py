import Jetson.GPIO as GPIO

import time

# Use numeração BOARD (pinos físicos)

GPIO.setmode(GPIO.BOARD)

servo_pin = 33  # exemplo (PWM compatível no Jetson)

GPIO.setup(servo_pin, GPIO.OUT)

pwm = GPIO.PWM(servo_pin, 50)  # 50Hz padrão servo

pwm.start(0)

def set_angle(angle):

    duty = 2 + (angle / 18)  # converte ângulo (0-180) pra duty cycle

    GPIO.output(servo_pin, True)

    pwm.ChangeDutyCycle(duty)

    time.sleep(0.5)

    GPIO.output(servo_pin, False)

    pwm.ChangeDutyCycle(0)

try:

    while True:

        set_angle(0)

        time.sleep(1)

        set_angle(90)

        time.sleep(1)

        set_angle(180)

        time.sleep(1)

except KeyboardInterrupt:

    pwm.stop()

    GPIO.cleanup()