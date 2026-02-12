from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from app.funcs.languages import *

def user_act_1_clbtn(lang):

    button_text = act_24_lang(lang)

    button = InlineKeyboardBuilder()
    button.row(InlineKeyboardButton(text=button_text[0],callback_data="c,search_id"))
    button.row(
        InlineKeyboardButton(text=button_text[1],callback_data="c,search_anime"),
        InlineKeyboardButton(text=button_text[2],callback_data="c,search_drama")
    )
    button.row(InlineKeyboardButton(text=button_text[3],callback_data="c,image"))
    button.row(
        InlineKeyboardButton(text=button_text[4],callback_data="c,manual"),
        InlineKeyboardButton(text=button_text[5],callback_data="c,sponsorship")
    )
    button.row(
        InlineKeyboardButton(text=button_text[6],callback_data="c,list"),
        InlineKeyboardButton(text=button_text[7],callback_data="c,lang")
    )

    return button.as_markup()

def user_act_2_clbtn(lang):

    button_text = act_25_lang(lang)

    button = InlineKeyboardBuilder()
    button.add(
        InlineKeyboardButton(text=button_text,callback_data="c,back")
    )
    button.adjust(1)

    return button.as_markup()

def user_act_3_clbtn(medias,lang,from_kawaii = []):

    button_text = act_25_lang(lang)
    num = 20
    button = InlineKeyboardBuilder()
    for i in medias:
        if num > 0:
            button.add(InlineKeyboardButton(text=f"🔹 {i['name']}",callback_data=f"s,media,{i['media_id']}"))
            num -= 1

    for i in from_kawaii:
        button.add(InlineKeyboardButton(text=f"🔍 {i['name']}",url=f"https://kawaii.uz/anime/{i['anime_id']}"))
        num -= 1

    button.add(InlineKeyboardButton(text=button_text,callback_data="s,back"))
    button.adjust(1)

    return button.as_markup()

def user_act_5_clbtn(lang,series_count,anime_id):

    button_text = act_26_lang(lang)

    button = InlineKeyboardBuilder()
    if series_count != 0:
        button.add(InlineKeyboardButton(text=button_text[0],callback_data=f"c,watch,{anime_id}"))
    button.add(InlineKeyboardButton(text=button_text[1],callback_data="c,back"))
    button.adjust(1)

    return button.as_markup()

def user_act_6_clbtn(lang, episodes, page, now_episode, anime_id):
    button_text = act_27_lang(lang)
    button = InlineKeyboardBuilder()

    start = page * 20 - 20
    end = page * 20

    if start < 0:
        start = 0

    episodes_cutted = episodes[start:end]

    for i in episodes_cutted:
        if now_episode == i['episode_num']:
            button.add(InlineKeyboardButton(text=f"[ {i['episode_num']} ]", callback_data="c,now"))
        else:
            button.add(InlineKeyboardButton(
                text=f"{i['episode_num']}",
                callback_data=f"c,episode,{i['episode_num']},{page},{anime_id}"
            ))

    button.adjust(5)

    # Sahifalash (pagination) tugmalari
    has_next = len(episodes) > end
    has_previous = page > 1

    if has_previous and has_next:
        button.row(
            InlineKeyboardButton(text=button_text[0], callback_data=f"c,previous,{page - 1},{anime_id},{now_episode}"),
            InlineKeyboardButton(text=button_text[1], callback_data=f"c,next,{page + 1},{anime_id},{now_episode}")
        )
    elif has_next:
        button.row(
            InlineKeyboardButton(text=button_text[1], callback_data=f"c,next,{page + 1},{anime_id},{now_episode}")
        )
    elif has_previous:
        button.row(
            InlineKeyboardButton(text=button_text[0], callback_data=f"c,previous,{page - 1},{anime_id},{now_episode}")
        )

    # Orqaga tugmasi
    button.row(InlineKeyboardButton(text=button_text[2], callback_data="c,back"))

    return button.as_markup()


def user_act_7_clbtn(lang, sponsors, bot_username):

    button_text = act_28_lang(lang)

    button = InlineKeyboardBuilder()

    for i in sponsors:
        button.add(InlineKeyboardButton(text=f"{i['channel_name']}",url=f"{i['channel_link']}"))

    button.add(InlineKeyboardButton(text=button_text,url=f"https://t.me/{bot_username}?start=check"))

    button.adjust(1)

    return button.as_markup()

def user_act_8_clbtn(lang):

    button_text = act_25_lang(lang)

    button = InlineKeyboardBuilder()

    button.add(InlineKeyboardButton(text=button_text,callback_data="s,back"))

    button.adjust(1)

    return button.as_markup()

def user_act_10_clbtn():
    button = InlineKeyboardBuilder()

    button.add(InlineKeyboardButton(text=f"🇺🇿O'zbekcha",callback_data="c,uz"))
    button.add(InlineKeyboardButton(text=f"🇷🇺Русский",callback_data="c,ru"))
    button.add(InlineKeyboardButton(text=f"🇺🇿Кирилча",callback_data="c,kiril"))

    button.adjust(2)

    return button.as_markup()

def user_act_11_clbtn(lang):

    button_text = act_25_lang(lang)

    button = InlineKeyboardBuilder()

    button.add(InlineKeyboardButton(text=f"🇺🇿O'zbekcha",callback_data="c,changelang,uz"))
    button.add(InlineKeyboardButton(text=f"🇷🇺Русский",callback_data="c,changelang,ru"))
    button.add(InlineKeyboardButton(text=f"🇺🇿Кирилча",callback_data="c,changelang,kiril"))
    button.add(InlineKeyboardButton(text=button_text,callback_data="s,back"))

    button.adjust(2)

    return button.as_markup()