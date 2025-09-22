import network
from machine import Pin
import asyncio

# LED used to show WiFi connection status
# Blinking - not connected
# Solid - connected

led = Pin("LED", Pin.OUT)


async def wifi(ssid, password):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(ssid, password)

    was_connected = False
    while True:
        if wlan.status() == 3:
            led.on()
            if not was_connected:        
                print('connected!')
                status = wlan.ifconfig()
                print( 'ip = ' + status[0] )
                was_connected = True
        else:
            led.toggle()
            was_connected = False
        await asyncio.sleep(1)