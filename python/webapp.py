from micro_server import MicroServer
import asyncio

async def webapp(effects_manager):
    get_handlers = {
        "/brightness" : effects_manager.get_brightness,
        "/effects" : effects_manager.get_effects,
        "/current_effect" : effects_manager.get_current_effect,
        "/settings" : effects_manager.get_settings
    }

    post_handlers = {
        "/brightness" : effects_manager.set_brightness,
        "/current_effect" : effects_manager.set_current_effect,
        "/settings" : effects_manager.set_setting
    }

    server = MicroServer(get_handlers, post_handlers)
    await server.start()
