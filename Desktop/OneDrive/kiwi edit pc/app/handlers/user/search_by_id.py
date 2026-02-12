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

user_search_by_id_router = Router()

class User(StatesGroup):
    menu = State()

class SeatchById(StatesGroup):
    search = State()
    menu = State()

class Media(StatesGroup):
    menu = State()

@user_search_by_id_router.message(ChatTypeFilter(chat_type=["group", "supergroup"]))
async def action(msg: Message, state: FSMContext):
    pass

@user_search_by_id_router.callback_query(F.data.startswith('c'),SeatchById.search)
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

@user_search_by_id_router.message(F.text, SeatchById.search)
async def action(msg: Message, state: FSMContext):

    media_id = msg.text

    user_id = msg.from_user.id
    lang = await get_user_lang(user_id,state)

    data = await state.get_data()
    message_id = data.get("message_id")

    if media_id.isdigit():
        media = get_media_base(media_id)

        if media:
        
            trailer_id = media["trailer_id"]

            name = media['name']
            genre = media['genre']
            dub = media['dub']
            status = media['status']
            series = int(media['series'])
            
            text = act_4_lang(lang,name,series,status,dub,genre)

            await state.set_state(Media.menu)

            try:
                await msg.answer_video(video=trailer_id,caption=text,parse_mode=ParseMode.HTML,reply_markup=user_act_5_clbtn(lang,series,media_id))
            except:
                await msg.answer_photo(photo=trailer_id,caption=text,parse_mode=ParseMode.HTML,reply_markup=user_act_5_clbtn(lang,series,media_id))

            try:
                await msg.bot.delete_message(chat_id=msg.chat.id,message_id=message_id)
            except:
                pass

        else:
            a = await msg.answer(act_19_lang(lang),parse_mode=ParseMode.HTML)
            await asyncio.sleep(3)
            await a.delete()
            await msg.delete()

    else:
        a = await msg.answer(act_20_lang(lang),parse_mode=ParseMode.HTML)
        await asyncio.sleep(3)
        await a.delete()
        await msg.delete()

        