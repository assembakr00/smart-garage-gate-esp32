import time
from machine import Pin

btn_entry = Pin(12, Pin.IN, Pin.PULL_DOWN)
btn_exit = Pin(14, Pin.IN, Pin.PULL_DOWN)

led_green = Pin(18, Pin.OUT)
led_red = Pin(19, Pin.OUT)
led_yellow = Pin(2, Pin.OUT)
led_blue = Pin(4, Pin.OUT)

cars = 0
led_green.value(1)
led_red.value(0)

while True:
    
    if btn_entry.value() == 1:
        if cars < 15:
            cars = cars + 1
            
            led_yellow.value(1)
            time.sleep(0.3)
            led_yellow.value(0)
        time.sleep(0.2)

    
    if btn_exit.value() == 1:
        if cars > 0:
            cars = cars - 1
            
            led_blue.value(1)
            time.sleep(0.3)
            led_blue.value(0)
        time.sleep(0.2)

    if cars == 15:
        led_green.value(0)
        led_red.value(1)
    else:
        led_green.value(1)
        led_red.value(0)

    time.sleep(0.05)