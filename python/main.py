from wifi import wifi
from effects_manager import EffectsManager
from webapp import webapp
import asyncio

effects_manager = EffectsManager()

ssid = 'DSSm2'
password = 'sg53xxsg143aw'


async def main():
    loop = asyncio.get_event_loop()
    print("Starting wifi status moinitor")
    loop.create_task(wifi(ssid, password))
    print("Starting server")
    loop.create_task(webapp(effects_manager))
    print("Starting effects_manager")
    loop.create_task(effects_manager.run())
    loop.run_forever()
                

asyncio.run(main())
