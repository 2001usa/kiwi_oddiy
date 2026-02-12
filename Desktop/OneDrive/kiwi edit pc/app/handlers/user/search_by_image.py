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
from app.keyboards.admin.keyboard_buttons import *
from aiogram.types import ChatJoinRequest
import io
from aiogram.types import InputFile
import re
from config import main_image

user_search_by_image_router = Router()

class User(StatesGroup):
    menu = State()
    search_by_image = State()

class Anime(StatesGroup):
    menu = State()

@user_search_by_image_router.message(ChatTypeFilter(chat_type=["group", "supergroup"]))
async def action(msg: Message, state: FSMContext):
    pass

@user_search_by_image_router.callback_query(F.data.startswith('c'),User.search_by_image)
async def action(call: CallbackQuery, state: FSMContext):

    user_id = call.from_user.id
    lang = await get_user_lang(user_id,state)

    bot = await call.bot.get_me()
    bot_username = bot.username

    await state.set_state(User.menu)
    try:
        await call.message.edit_caption(caption=act_1_lang(lang,bot_username),reply_markup=user_act_1_clbtn(lang),parse_mode=ParseMode.HTML)
    except:
        await call.message.answer_photo(photo=main_image,caption=act_1_lang(lang,bot_username),reply_markup=user_act_1_clbtn(lang),parse_mode=ParseMode.HTML)
        await call.message.delete()
            
@user_search_by_image_router.message(F.photo, User.search_by_image)
async def action(msg: Message, state: FSMContext):

    data = await state.get_data()
    message_id = data.get("message_id")

    user_id = msg.from_user.id
    lang = await get_user_lang(user_id,state)

    photo = msg.photo[-1]
    file = await msg.bot.get_file(photo.file_id)
    
    os.makedirs("downloads",exist_ok=True)
    file_path = f"downloads/{photo.file_id}.jpg"

    bot = await msg.bot.get_me()
    bot_username = bot.username

    await msg.bot.download(file, destination=file_path)
    await state.update_data(path = file_path)

    a = await msg.answer(act_22_lang(lang),parse_mode=ParseMode.HTML)
    
    image = await searching_anime_by_image(file_path)

    if image != "Error" and len(image['result'])>0:
        text = act_21_lang(lang)

        google = []
        base = []

        for i in image['result']:
            if i['anilist']['isAdult'] == False:

                title = i['anilist']['title']['english']
                if not title:
                    title = i['anilist']['title']['romaji']

                media = search_anime_from_kawaii(bot_username,title)

                if media:
                    for i in media:
                        google.append(f"""<b>🔍{i['name']}</b> - <a href="https://kawaii.uz/anime/{i['anime_id']}">🔹Kawaii Uz</a> \n-\n""")
                else:
                    google.append(f"""<b>🔍{title}</b> - <a href="https://www.google.com/search?q={title.replace(' ','+')}+media">✨Googleda</a> \n-\n""")

        for i in base:
            if (len(re.sub(r'<.*?>', '', text)) + len(re.sub(r'<.*?>', '', i))) < 1024:
                text += i
            else:
                break

        for i in google:
            if (len(re.sub(r'<.*?>', '', text)) + len(re.sub(r'<.*?>', '', i))) < 1024:
                text += i
            else:
                break

        b = await msg.bot.edit_message_caption(
            caption=text,
            chat_id=msg.from_user.id,
            message_id=message_id,
            parse_mode=ParseMode.HTML,
            reply_markup=user_act_2_clbtn(lang)
        )
        await state.update_data(message_id = b.message_id)
        await a.delete()

    else:
        text = act_23_lang(lang)
        b = await msg.bot.edit_message_caption(
            caption=text,
            chat_id=msg.from_user.id,
            message_id=message_id,
            parse_mode=ParseMode.HTML,
            reply_markup=user_act_2_clbtn(lang)
        )
        await state.update_data(message_id = b.message_id)

    await a.delete()
    await msg.delete()


