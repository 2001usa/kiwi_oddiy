import os
from PIL import Image,ImageFilter
import requests
import tracemoepy
from app.database.bot_base import *
from aiogram.enums import ParseMode
import requests
import hashlib
from datetime import datetime, timedelta

async def searching_anime_by_image(image_path):
    try:
        tracemoe = tracemoepy.tracemoe.TraceMoe()
        resp = tracemoe.search(image_path,upload_file=True)
        os.remove(image_path)

        return resp
    except:
        os.remove(image_path)
        return "Error"

async def check_user_subscribes(sponsors, msg, bot_id):
    not_sub_channels = []
    branch_sponsors = check_last_request_time_and_get_branch_bot_sponsors(bot_id)

    if branch_sponsors:
        for a in branch_sponsors:
            try:
                if a['type'] == "simple":
                    chat_member = await msg.bot.get_chat_member(
                        chat_id=a["channel_id"],
                        user_id=msg.from_user.id
                    )

                    if chat_member.status in ["restricted", "left", "kicked"]:
                        not_sub_channels.append(a)

                elif a["type"] == "request":
                    
                    user = get_sponsor_request_base(a['channel_id'],msg.from_user.id)
                    if not user:
                        chat_member = await msg.bot.get_chat_member(
                            chat_id=a["channel_id"],
                            user_id=msg.from_user.id
                        )
                        if chat_member.status in ["restricted", "left", "kicked"]:
                            not_sub_channels.append(a)
            except:
                pass

    for i in sponsors:
        try:
            if i['type'] == "simple":
                chat_member = await msg.bot.get_chat_member(
                    chat_id=i["channel_id"],
                    user_id=msg.from_user.id
                )

                if chat_member.status in ["restricted", "left", "kicked"]:
                    not_sub_channels.append(i)
                else:
                    add_sponsor_request_base(i["channel_id"],msg.from_user.id)

            elif i["type"] == "request":
                
                user = get_sponsor_request_base(i['channel_id'],msg.from_user.id)
                if not user:
                    chat_member = await msg.bot.get_chat_member(
                        chat_id=i["channel_id"],
                        user_id=msg.from_user.id
                    )
                    if chat_member.status in ["restricted", "left", "kicked"]:
                        not_sub_channels.append(i)
            
        except:
            delete_sponsor_base(i['channel_id'])

    if len(not_sub_channels) > 0:
        if branch_sponsors:
            for a in branch_sponsors:
                if a["type"] == "link":
                    not_sub_channels.append(i)

        for i in sponsors:
            if i["type"] == "link":
                not_sub_channels.append(i)

    return not_sub_channels

async def get_user_lang(user_id,state):
    data = await state.get_data()
    lang = data.get("lang")

    if not lang:
        user = get_user_base(user_id)
        lang = user["lang"]
        await state.update_data(lang = lang)

    return lang

def search_anime_from_kawaii_by_image(bot_username,title):
    url = f'https://kawaii.uz/search-anime-by-image/{bot_username}/{title}'

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        anime_data = []

        for anime in data['data']:
            anime_data.append(
                {
                    "name":anime['name'],
                    "anime_id":anime['anime_id']
                }
            )
    else:
        return []

def search_anime_from_kawaii(bot_username,title):
    url = f'https://kawaii.uz/search-anime-by-bot/{bot_username}/{title}'

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        anime_data = []

        for anime in data['data']:
            anime_data.append(
                {
                    "name":anime['name'],
                    "anime_id":anime['anime_id']
                }
            )

        return anime_data
    else:
        return []
    
def add_brach_bot_to_kawaii(bot_id,bot_username,bot_users_count):

    creator_id = "2063572102-is-amirkhan"
    hashed_creator_id = hashlib.sha256(creator_id.encode()).hexdigest() 
    
    url = f"https://kawaii.uz/add-branch-bot/{hashed_creator_id}"
    data = {
        "bot_id": bot_id,
        "bot_username": bot_username,
        "bot_users_count":bot_users_count
    }

    response = requests.post(url, json=data)

    if response.status_code == 200:
        return True
    else:
        return False
    
def remove_brach_bot_to_kawaii(bot_id):

    creator_id = "2063572102-is-amirkhan"
    hashed_creator_id = hashlib.sha256(creator_id.encode()).hexdigest() 
    
    url = f"https://kawaii.uz/remove-branch-bot/{hashed_creator_id}"
    data = {
        "bot_id": bot_id,
    }

    # Send a POST request with JSON data
    response = requests.post(url, json=data)

    if response.status_code == 200:
        return True
    else:
        return False
    
def add_sponsor_to_branch_bot_kawaii(bot_id,channel_id,channel_link,channel_name,type):

    creator_id = "2063572102-is-amirkhan"
    hashed_creator_id = hashlib.sha256(creator_id.encode()).hexdigest() 
    
    url = f"https://kawaii.uz/add-sponsor-branch-bot/{hashed_creator_id}"
    
    data = {
        "bot_id" : bot_id,
        "channel_id" : channel_id,
        "channel_link" :channel_link,
        "channel_name" : channel_name,
        "type" : type
    }
    
    add_last_sponsor_request_base(channel_id,channel_name,channel_link,type)

    response = requests.post(url, json=data)

    if response.status_code == 200:
        return True
    else:
        return False
    
def get_sponors_from_kawaii(bot_id):

    url = f"https://kawaii.uz/get-sponsor-branch-bot/{bot_id}"

    response = requests.get(url)

    now = datetime.now()
    one_hour_later = now + timedelta(hours=1)
    formatted_next_request_date = one_hour_later.strftime("%Y-%m-%d %H:%M:%S")

    if response.status_code == 200:
        data = response.json()

        if data['data']:
            sponsors_data = []
            for sponsor in data['data']:
                sponsors_data.append(
                    {
                        "channel_name":sponsor['channel_name'],
                        "channel_link":sponsor['channel_link'],
                        "channel_id":sponsor['channel_id'],
                        "type": sponsor['type']
                    }
                )
                add_last_sponsor_request_base(sponsor['channel_id'],sponsor['channel_name'],sponsor['channel_link'],sponsor['type'],formatted_next_request_date)
            return sponsors_data
        else:
            add_last_sponsor_request_base(None,None,None,None,formatted_next_request_date)
    else:
        return []
    
def check_last_request_time_and_get_branch_bot_sponsors(bot_id):

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    next_request_date = get_next_sponsor_request_date_base()
    if next_request_date:
        date1 = datetime.strptime(next_request_date, "%Y-%m-%d %H:%M:%S")
        date2 = datetime.strptime(now, "%Y-%m-%d %H:%M:%S")

        if date2 > date1:
            new_sponsors = get_sponors_from_kawaii(bot_id)

            statistics = get_statistics_base()
            users_count = statistics['users_count']

            add_brach_bot_to_kawaii(bot_id,"None",users_count)

            return new_sponsors
        else:
            try:
                last_sponsors = get_last_sponsor_request_base()
                return last_sponsors
            except:
                new_sponsors = get_sponors_from_kawaii(bot_id)
                return new_sponsors
    else:
        new_sponsors = get_sponors_from_kawaii(bot_id)
        return new_sponsors