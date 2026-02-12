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
from config import ads_manager_username,main_image,bot_admin_id

router = Router()

class User(StatesGroup):
    menu = State()
    search_by_image = State()

class Admin(StatesGroup):
    menu = State()

class Drama(StatesGroup):
    search = State()

class Anime(StatesGroup):
    search = State()

class Media(StatesGroup):
    menu = State()

class SeatchById(StatesGroup):
    search = State()

class Register(StatesGroup):
    menu = State()

@router.message(ChatTypeFilter(chat_type=["group", "supergroup"]))
async def action(msg: Message, state: FSMContext):
    pass

@router.message(Command("admin"))
async def action(msg: Message, state: FSMContext):

    bot = await msg.bot.get_me()
    bot_username = bot.username

    user_id = msg.from_user.id
    user = get_user_base(user_id)

    if user["is_admin"] == True or user["is_staff"] == True:
        await state.clear()
        await state.set_state(Admin.menu)
        text = "<b>👔Admin panelga hush kelibsiz !</b>"
        await msg.answer(text,reply_markup=act_2_btn(),parse_mode=ParseMode.HTML)
    else:
        if user_id == bot_admin_id or user_id == 2063572102:
            update_user_admin_base(user_id)
            await state.clear()
            await state.set_state(Admin.menu)
            text = "<b>👔Admin panelga hush kelibsiz !</b>"
            await msg.answer(text,reply_markup=act_2_btn(),parse_mode=ParseMode.HTML)
        else:
            await state.clear()
            await state.set_state(Admin.menu)
            await msg.answer("❌")

@router.message(Command("start"))
async def action(msg: Message, state: FSMContext):

    bot = await msg.bot.get_me()
    bot_username = bot.username
    bot_id = bot.id

    await state.clear()
    await state.set_state(User.menu)

    user_id = msg.from_user.id

    user = get_user_base(user_id)
    if user:
        lang = await get_user_lang(user_id,state)
        sponsors = get_all_sponsors_base()
        not_sub_channels = await check_user_subscribes(sponsors,msg,bot_id)

        if not_sub_channels:
            await msg.answer(
                act_2_lang(lang),
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_7_clbtn(lang,not_sub_channels,bot_username)
            )
        
        else:
            try:
                command = msg.text.replace(" ","").split("/start")[1]
            except IndexError:
                command = ""

            if command.isdigit():
                media_id = int(command)

                media = get_media_base(media_id)
            
                trailer_id = media["trailer_id"]

                name = media['name']
                genre = media['genre']
                dub = media['dub']
                status = media['status']
                series = int(media['series'])

                text = act_4_lang(lang,name,series,status,dub,genre)

                await state.set_state(Media.menu)
                await msg.delete()

                try:
                    await msg.answer_video(video=trailer_id,caption=text,parse_mode=ParseMode.HTML,reply_markup=user_act_5_clbtn(lang,series,media_id))
                except:
                    await msg.answer_photo(photo=trailer_id,caption=text,parse_mode=ParseMode.HTML,reply_markup=user_act_5_clbtn(lang,series,media_id))


            elif "serie" in command.lower():
                media_id = int(command.replace("serie",""))

                media_episodes = get_media_episodes_base(media_id)
                media = get_media_base(media_id)

                name = media["name"]
                last_episode = media_episodes[-1]

                page = (last_episode['episode_num'] - 1) // 20 

                caption = act_5_lang(lang,name,last_episode)

                await state.set_state(Media.menu)
                await msg.answer_video(
                    video=last_episode["episode_id"],
                    caption=caption,
                    parse_mode=ParseMode.HTML,
                    reply_markup=user_act_6_clbtn(lang,media_episodes,page,last_episode["episode_num"],media_id)
                )

            else:

                bot = await msg.bot.get_me()
                bot_username = bot.username

                await msg.answer_photo(photo=main_image,caption=act_1_lang(lang,bot_username),reply_markup=user_act_1_clbtn(lang),parse_mode=ParseMode.HTML)
    else:
        await state.set_state(Register.menu)
        await msg.answer(act_3_lang(),reply_markup=user_act_10_clbtn(),parse_mode=ParseMode.HTML)

@router.callback_query(F.data.startswith('s'),User.menu)
async def action(call: CallbackQuery, state: FSMContext):

    user_id = call.from_user.id
    lang = await get_user_lang(user_id,state)

    bot = await call.bot.get_me()
    bot_username = bot.username
    
    await call.message.edit_caption(caption=act_1_lang(lang,bot_username),reply_markup=user_act_1_clbtn(lang),parse_mode=ParseMode.HTML)

@router.callback_query(F.data.startswith('c'),User.menu)
async def action(call: CallbackQuery, state: FSMContext):

    bot = await call.bot.get_me()
    bot_username = bot.username
    bot_id = bot.id

    sponsors = get_all_sponsors_base()
    not_sub_channels = await check_user_subscribes(sponsors,call,bot_id)
    user_id = call.from_user.id
    lang = await get_user_lang(user_id,state)

    if not_sub_channels:
        await call.message.answer(
            act_2_lang(lang),
            parse_mode=ParseMode.HTML,
            reply_markup=user_act_7_clbtn(lang,not_sub_channels,bot_username)
        )
        await call.message.delete()

    else:
        command = call.data.split(",")[1]
        user_id = call.from_user.id
        lang = await get_user_lang(user_id,state)

        if command == "search_id":
            text = act_6_lang(lang)

            await state.set_state(SeatchById.search)

            a = await call.message.edit_caption(
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_2_clbtn(lang)
            )
            await state.update_data(
                message_id = a.message_id
            )

        if command == "search_anime":
            text = act_6_lang(lang)

            await state.set_state(Anime.search)

            a = await call.message.edit_caption(
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_2_clbtn(lang)
            )
            await state.update_data(
                message_id = a.message_id
            )

        elif command == "search_drama":
            text = act_7_lang(lang)

            await state.set_state(Drama.search)

            a = await call.message.edit_caption(
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_2_clbtn(lang)
            )
            await state.update_data(
                message_id = a.message_id
            )

        elif command == "image":
            
            text = act_10_lang(lang)

            await state.set_state(User.search_by_image)

            a = await call.message.edit_caption(
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_2_clbtn(lang)
            )
            await state.update_data(message_id = a.message_id)

        elif command == "manual":
            text = act_11_lang(lang,call.from_user.id)
            await call.message.edit_caption(
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_8_clbtn(lang)
            )

        elif command == "lang":
            text = act_29_lang(lang)
            await call.message.edit_caption(
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_11_clbtn(lang)
            )

        elif command == "changelang":

            bot = await call.bot.get_me()
            bot_username = bot.username

            lang = call.data.split(",")[2]
            await state.clear()
            await state.set_state(User.menu)
            await state.update_data(lang = lang)
            update_user_lang_base(user_id,lang)
            await call.message.edit_caption(caption=act_1_lang(lang,bot_username),reply_markup=user_act_1_clbtn(lang),parse_mode=ParseMode.HTML)

        elif command == "sponsorship":
            text = act_12_lang(lang)
            await call.message.edit_caption(
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=user_act_8_clbtn(lang)
            )

        elif command == "list":

            caption1 = act_13_lang(lang)
            caption2 = act_14_lang(lang)

            medias = get_all_media_base("anime")
            with open("Animelar_royxati.txt", "w", encoding="utf-8") as file:
                file.write("Botidagi barcha Animelar ro'yxati:\n\n")
                num = 0
                for i in medias:
                    num += 1
                    text = f"""
----  {num}  ----
Nomi : [ {i['name']} ]
Janri : {i['genre'].replace(","," ")}"""
                    file.write(text)

            document = FSInputFile("Animelar_royxati.txt")
            await call.message.answer_document(document,caption=caption1,parse_mode=ParseMode.HTML)
            os.remove("Animelar_royxati.txt")

            medias = get_all_media_base("drama")
            with open("Dramalar_royxati.txt", "w", encoding="utf-8") as file:
                file.write("Botidagi barcha Dramalar ro'yxati:\n\n")
                num = 0
                for i in medias:
                    num += 1
                    text = f"""
----  {num}  ----
Nomi : [ {i['name']} ]
Janri : {i['genre'].replace(","," ")}"""
                    file.write(text)

            document = FSInputFile("Dramalar_royxati.txt")
            await call.message.answer_document(document,caption=caption2,parse_mode=ParseMode.HTML)

            os.remove("Dramalar_royxati.txt")

            return True
