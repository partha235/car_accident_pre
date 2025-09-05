# for buzzer
from machine import Pin
from utime import sleep_ms

buz=Pin(25,Pin.OUT)

while True:
    buz.value(not buz.value())
    print(buz.value())
    sleep_ms(1000)