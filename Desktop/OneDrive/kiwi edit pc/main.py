from aiogram import Bot, Dispatcher
import logging
import asyncio
import os
import zipfile
from datetime import datetime
from app.handlers.admin.admin_actions import admin_router
from app.handlers.admin.add_media import add_media_router
from app.handlers.admin.add_episode import add_episode_router
from app.handlers.admin.edit_media import edit_media_router
from app.handlers.admin.edit_episode import edit_episode_router
from app.handlers.admin.send_message import send_message_router
from app.handlers.admin.sponsor import sponsor_router
from app.handlers.admin.staff import staff_router
from app.handlers.admin.post_media import post_media_router
from app.handlers.admin.post_episode import post_media_episode_router
from app.handlers.user.user_actions import router
from app.handlers.user.search_anime import user_search_router
from app.handlers.user.search_drama import user_search_drama_router
from app.handlers.user.media import user_media_router
from app.handlers.user.search_by_image import user_search_by_image_router
from app.handlers.user.chat_request import request_router
from app.handlers.user.search_by_id import user_search_by_id_router
from app.handlers.user.register import register_router
from config import token

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs.txt'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def zip_log_file():
    """Check if logs.txt exceeds 10MB and zip it if necessary."""
    log_file = 'logs.txt'
    max_size = 10 * 1024 * 1024

    if os.path.exists(log_file):
        file_size = os.path.getsize(log_file)
        if file_size > max_size:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            zip_filename = f'logs_{timestamp}.zip'
            
            try:
                with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
                    zipf.write(log_file, log_file)
                
                open(log_file, 'w').close()
                logger.info(f"Log file zipped as {zip_filename} and logs.txt cleared.")
                
            except Exception as e:
                logger.error(f"Failed to zip log file: {str(e)}")

async def check_log_size_periodically():
    """Periodically check the log file size every 5 minutes."""
    while True:
        zip_log_file()
        await asyncio.sleep(3600)

async def main():
    try:
        bot = Bot(token=token)
        dp = Dispatcher()

        dp.include_router(request_router)
        dp.include_router(register_router)
        dp.include_router(router)
        dp.include_router(admin_router)
        dp.include_router(add_episode_router)
        dp.include_router(add_media_router)
        dp.include_router(edit_media_router)
        dp.include_router(edit_episode_router)
        dp.include_router(send_message_router)
        dp.include_router(post_media_router)
        dp.include_router(post_media_episode_router)
        dp.include_router(sponsor_router)
        dp.include_router(staff_router)
        dp.include_router(user_search_router)
        dp.include_router(user_search_by_id_router)
        dp.include_router(user_search_drama_router)
        dp.include_router(user_media_router)
        dp.include_router(user_search_by_image_router)

        zip_log_file()

        asyncio.create_task(check_log_size_periodically())

        logger.info("Bot is starting...")
        await dp.start_polling(bot)

    except Exception as e:
        logger.exception("An error occurred during bot execution: %s", str(e))
        raise

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.exception("Bot stopped due to an error: %s", str(e))
        print("Bot to'xtatildi")