import RPi.GPIO as GPIO
import time as time
GPIO.setmode(GPIO.BCM)
BUTTON_PIN = 12
PIN_LumiereJaune=15
PIN_LumiereRouge=14
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(PIN_LumiereJaune, GPIO.OUT)
GPIO.setup(PIN_LumiereRouge, GPIO.OUT)

try:
    while True:
        if GPIO.input(BUTTON_PIN) == GPIO.LOW:
            print("Bouton appuyé")
            GPIO.output(PIN_LumiereJaune, GPIO.HIGH)
            GPIO.output(PIN_LumiereRouge, GPIO.LOW)
        else:
            print("Bouton relâché")
            GPIO.output(PIN_LumiereJaune, GPIO.LOW)
            GPIO.output(PIN_LumiereRouge, GPIO.HIGH)
        time.sleep(0.1)
except KeyboardInterrupt:
    GPIO.cleanup()
