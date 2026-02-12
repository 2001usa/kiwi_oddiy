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
from config import main_image

trailers_base_chat = -1001990975355
series_base_chat = -1002076256295

user_search_router = Router()

class User(StatesGroup):
    menu = State()

class Anime(StatesGroup):
    search = State()
    menu = State()

class Media(StatesGroup):
    menu = State()

@user_search_router.message(ChatTypeFilter(chat_type=["group", "supergroup"]))
async def action(msg: Message, state: FSMContext):
    pass

@user_search_router.callback_query(F.data.startswith('c'),Anime.search)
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
            
@user_search_router.callback_query(F.data.startswith('s'),Anime.search)
async def action(call: CallbackQuery, state: FSMContext):

    command = call.data.split(",")[1]
    user_id = call.from_user.id
    lang = await get_user_lang(user_id,state)

    if command == "media":
        media_id = int(call.data.split(",")[2])
        media = get_media_base(media_id)
        
        trailer_id = media["trailer_id"]

        name = media['name']
        genre = media['genre']
        dub = media['dub']
        status = media['status']
        series = int(media['series'])

        text = act_4_lang(lang,name,series,status,dub,genre)

        await state.set_state(Media.menu)

        try:
            await call.message.answer_video(video=trailer_id,caption=text,parse_mode=ParseMode.HTML,reply_markup=user_act_5_clbtn(lang,series,media_id))
        except:
            await call.message.answer_photo(photo=trailer_id,caption=text,parse_mode=ParseMode.HTML,reply_markup=user_act_5_clbtn(lang,series,media_id))

        await call.message.delete()

    else:

        bot = await call.bot.get_me()
        bot_username = bot.username

        await state.clear()
        await state.set_state(User.menu)
        await call.message.answer_photo(photo=main_image,caption=act_1_lang(lang,bot_username),reply_markup=user_act_1_clbtn(lang),parse_mode=ParseMode.HTML)
        await call.message.delete()

@user_search_router.message(F.text, Anime.search)
async def action(msg: Message, state: FSMContext):

    data = await state.get_data()
    message_id = data.get("message_id")

    user_id = msg.from_user.id
    lang = await get_user_lang(user_id,state)

    name = msg.text
    medias = search_media_base(name,"anime")

    bot = await msg.bot.get_me()
    bot_username = bot.username

    from_kawaii = search_anime_from_kawaii(bot_username,name)

    if medias or from_kawaii:
        await msg.answer(act_17_lang(lang),parse_mode=ParseMode.HTML,reply_markup=user_act_3_clbtn(medias,lang,from_kawaii))
    else:
        a =await msg.answer(act_18_lang(lang,name),parse_mode=ParseMode.HTML,reply_markup=user_act_2_clbtn(lang))
        await state.update_data(message_id = a.message_id)
    
    try:
        await msg.bot.delete_message(chat_id=msg.chat.id,message_id=message_id)
    except:
        pass