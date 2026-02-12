from aiogram import F,Router
from aiogram.types import Message,CallbackQuery,InlineQuery,InlineQueryResultArticle
from aiogram.types.input_text_message_content import InputTextMessageContent
from aiogram.types.link_preview_options import LinkPreviewOptions
from aiogram.filters import CommandStart,Command
from aiogram.fsm.state import StatesGroup,State
from aiogram.fsm.context import FSMContext
from app.database.bot_base import *
from app.funcs.languages import *
from app.keyboards.user.inline_buttons import *
from aiogram.enums import ParseMode,InlineQueryResultType
import asyncio
from aiogram.types.input_media_video import InputMediaVideo
from aiogram.types.input_media_photo import InputMediaPhoto
from app.funcs.functions import *
from datetime import *
from app.keyboards.admin.keyboard_buttons import *
from aiogram.types import ReplyKeyboardRemove
from app.funcs.filters.chat_filter import ChatTypeFilter
import random
from aiogram.types import FSInputFile
from app.keyboards.admin.keyboard_buttons import *
from aiogram.types import ChatJoinRequest
import io
from aiogram.types import InputFile
import re
import aiohttp
from config import main_image

register_router = Router()

class User(StatesGroup):
    menu = State()

class Register(StatesGroup):
    menu = State()

@register_router.callback_query(F.data.startswith('c'),Register.menu)
async def action(call: CallbackQuery, state: FSMContext):

    user_id = call.from_user.id
    username = call.from_user.username
    lang = call.data.split(",")[1]

    add_user_base(user_id,username,lang)
    
    await state.set_state(User.menu)
    await state.update_data(lang = lang)

    bot = await call.bot.get_me()
    bot_username = bot.username

    await call.message.answer_photo(photo=main_image,caption=act_1_lang(lang,bot_username),reply_markup=user_act_1_clbtn(lang),parse_mode=ParseMode.HTML)
    await call.message.delete()
