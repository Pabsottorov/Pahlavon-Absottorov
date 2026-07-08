import asyncio
import logging
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from aiogram import Bot, Dispatcher
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

from database.db import init_db
from handlers.admin import router as admin_router
from handlers.user import router as user_router
from utils.config import (
    BOT_TOKEN,
    WEBHOOK_ENABLED,
    WEBHOOK_PATH,
    WEBHOOK_SECRET,
    WEBHOOK_URL,
    WEB_SERVER_HOST,
    WEB_SERVER_PORT,
)


def create_dispatcher() -> Dispatcher:
    dp = Dispatcher()
    dp.include_router(user_router)
    dp.include_router(admin_router)
    return dp


async def healthcheck(_: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})


async def index(_: web.Request) -> web.Response:
    return web.Response(text="Notary appeal bot ishlayapti.")


async def on_startup(bot: Bot) -> None:
    await init_db()
    if WEBHOOK_ENABLED and WEBHOOK_URL:
        await bot.set_webhook(
            url=WEBHOOK_URL,
            secret_token=WEBHOOK_SECRET,
            drop_pending_updates=True,
        )
        logging.info("Webhook o‘rnatildi: %s", WEBHOOK_URL)


async def on_shutdown(bot: Bot) -> None:
    await bot.session.close()


async def start_polling() -> None:
    await init_db()
    bot = Bot(token=BOT_TOKEN)
    dp = create_dispatcher()

    try:
        await bot.delete_webhook(drop_pending_updates=True)
        logging.info("Polling rejimi ishga tushmoqda...")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


def start_webhook() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    bot = Bot(token=BOT_TOKEN)
    dp = create_dispatcher()
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    app = web.Application()
    app.router.add_get("/", index)
    app.router.add_get("/health", healthcheck)

    SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=WEBHOOK_SECRET,
    ).register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)

    logging.info("Webhook rejimi ishga tushmoqda: %s", WEBHOOK_PATH)
    web.run_app(app, host=WEB_SERVER_HOST, port=WEB_SERVER_PORT)


if __name__ == "__main__":
    try:
        if WEBHOOK_ENABLED:
            start_webhook()
        else:
            logging.basicConfig(
                level=logging.INFO,
                format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            )
            asyncio.run(start_polling())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")
