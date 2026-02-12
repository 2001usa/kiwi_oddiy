from config import ads_manager_username

def act_1_lang(lang,bot_username):
    if lang == "uz":
        text = f"""
✨<b>{bot_username.replace('_','').replace('bot','')}</b> botimizga hush kelibsiz. 
-
<i>©️Bot <a href="https://t.me/Anime_uzb_kawaii">Kawaii Uz</a> tomonidan yaratildi</i>
"""
        
    elif lang == "ru":
        text = f"""
✨Добро пожаловать в наш бот <b>{bot_username.replace('_','').replace('bot','')}</b>.
-
<i>©️Бот создан <a href="https://t.me/Anime_uzb_kawaii">Kawaii Uz</a></i>
"""
        
    elif lang == "kiril":
        text = f"""
✨<b>{bot_username.replace('_','').replace('bot','')}</b> ботимизга хуш келибсиз. 
-
<i>©️Бот <a href="https://t.me/Anime_uzb_kawaii">Kawaii Uz</a> томонидан яратилган</i>
"""
        
    return text

def act_2_lang(lang):
    if lang == "uz":
        text = f"<b>⚠️Avval homiy kanallarga a'zo bo'ling</b>"
        
    elif lang == "ru":
        text = f"<b>⚠️Сначала подпишитесь на спонсируемые каналы</b>"
        
    elif lang == "kiril":
        text = f"<b>⚠️Аввал ҳомий каналларга аъзо бўлинг</b>"
        
    return text

def act_3_lang():
    text = f"""
🇺🇿 <b>Bot tilini tanlang</b>
-
🇷🇺 <b>Выберите язык бота</b>
-
🇺🇿 <b>Бот тилини танланг</b>
"""
        
    return text

def act_4_lang(lang,name,series,status,dub,genre):

    if lang == "uz":
        if status == "loading":
            status_text = "🔸OnGoing"
        elif status == "finished":
            status_text = "🔹Tugallangan"

        text = f"""
🏷<i>Nomi:</i> <b>{name}</b>
┌──────────
├📚 <i>Janri:</i>  <b>{genre.replace(","," , ")}</b>
├🎙 <i>Ovoz berdi:</i>  <b>{dub}</b>
├🎞 <i>Qismlar soni:</i>  <b>{series} ta</b>
└──────────┐
🧮<i>Status:</i> <b>{status_text}</b>
    """
        
    elif lang == "ru":

        if status == "loading":
            status_text = "🔸Онгоинг"
        elif status == "finished":
            status_text = "🔹Завершён"

        text = f"""
🏷<i>Название:</i> <b>{name}</b>
┌──────────
├📚 <i>Жанр:</i>  <b>{genre.replace(","," , ")}</b>
├🎙 <i>Озвучка:</i>  <b>{dub}</b>
├🎞 <i>Количество серий:</i>  <b>{series}</b>
└──────────┐
🧮<i>Статус:</i> <b>{status_text}</b>
    """
        
    elif lang == "kiril":
        if status == "loading":
            status_text = "🔸Онгоинг"
        elif status == "finished":
            status_text = "🔹Тугалланган"

        text = f"""
🏷<i>Номи:</i> <b>{name}</b>
┌──────────
├📚 <i>Жанри:</i>  <b>{genre.replace(",", " , ")}</b>
├🎙 <i>Овоз берди:</i>  <b>{dub}</b>
├🎞 <i>Қисмлар сони:</i>  <b>{series} та</b>
└──────────┐
🧮<i>Статус:</i> <b>{status_text}</b>
    """
        
    return text

def act_5_lang(lang,name,last_episode):
    if lang == "uz":
        text = f"""
<b>{name}</b>
<i>{last_episode['episode_num']} - qism</i>
"""
        
    elif lang == "ru":
        text = f"""
<b>{name}</b>
<i>{last_episode['episode_num']} - серия</i>
"""

        
    elif lang == "kiril":
        text = f"""
<b>{name}</b>
<i>{last_episode['episode_num']} - қисм</i>
"""
        
    return text

def act_6_lang(lang):
    if lang == "uz":
        text = f"<b>🔍Qidirilishi kerak bo'lgan anime yoki drama kodini yuboring</b>"
        
    elif lang == "ru":
        text = f"<b>🔍Отправьте код аниме или дорамы, который нужно найти</b>"
        
    elif lang == "kiril":
        text = f"<b>🔍Қидирилиши керак бўлган аниме ёки драма кодини юборинг</b>"
        
    return text

def act_7_lang(lang):
    if lang == "uz":
        text = f"<b>🔍Qidirilishi kerak bo'lgan anime nomini yuboring</b>"
        
    elif lang == "ru":
        text = f"<b>🔍Отправьте название аниме, которое нужно найти</b>"
        
    elif lang == "kiril":
        text = f"<b>🔍Қидирилиши керак бўлган аниме номини юборинг</b>"
        
    return text

def act_9_lang(lang):
    if lang == "uz":
        text = f"<b>🔍Qidirilishi kerak bo'lgan drama nomini yuboring</b>"
        
    elif lang == "ru":
        text = f"<b>🔍Отправьте название дорамы, которое нужно найти</b>"
        
    elif lang == "kiril":
        text = f"<b>🔍Қидирилиши керак бўлган драма номини юборинг</b>"
        
    return text

def act_10_lang(lang):
    if lang == "uz":
        text = """
<b>🔍Qidirilishi kerak bo'gan anime rasmni kiriting</b>
-
<b>‼️DIQQAT</b>
<i>Yaxshi natija olish uchun animeni videosidan skrinshot olib aynan anime tasvirlangan joyini qirqib keyin rasmni yuboring. Animening Posteri yoki Bannerlarini yubormang !</i>
"""
        
    elif lang == "ru":
        text = """
<b>🔍Отправьте изображение аниме, которое нужно найти</b>
-
<b>‼️ВНИМАНИЕ</b>
<i>Для лучшего результата сделайте скриншот из видео аниме и вырежьте только тот участок, где изображен аниме. Не отправляйте постеры или баннеры аниме!</i>
"""
        
    elif lang == "kiril":
        text = """
<b>🔍Қидирилиши керак бўлган аниме расмини юборинг</b>
-
<b>‼️ДИҚҚАТ</b>
<i>Яхши натижа олиш учун аниме видеосидан скриншот олиб айнан аниме тасвирланган жойини қирқиб кейин расмни юборинг. Анименинг Постери ёки Баннерларини юборманг!</i>
"""
        
    return text

def act_11_lang(lang,user_id):
    if lang == "uz":
        text = f"""
📚<b>Botini ishlatish bo'yicha qo'llanma : </b>
-
🔍<b>Anime Qidirish</b> - Botda mavjud bo'lgan animelarni qidirish uchun ishlatiladi. 
🔍<b>Drama Qidirish</b> - Botda mavjud bo'lgan dramalarni qidirish uchun ishlatiladi. 
💸<b>Reklama</b>  - bot adminlari bilan reklama yoki homiylik yuzasidan aloqaga chiqish.
🏙<b>Rasm Orqali Anime Qidiruv</b>  - Nomini topa olmayotgan animeingizni rasm orqali topib beradi.
📓<b>Ro'yxat</b>  - Botga joylangan Anime va Dramalar ro'yhati.
-
🆔Botdagi ID ingiz : <code>{user_id}</code>
"""
        
    elif lang == "ru":
        text = f"""
📚<b>Инструкция по использованию бота:</b>
-
🔍<b>Поиск аниме</b> - используется для поиска доступных аниме в боте. 
🔍<b>Поиск дорамы</b> - используется для поиска доступных дорам в боте. 
💸<b>Реклама</b> - связаться с администраторами бота по вопросам рекламы или спонсорства.
🏙<b>Поиск аниме по изображению</b> - найдет аниме по изображению, если вы не можете найти его по названию.
📓<b>Список</b> - список аниме и дорам, загруженных в бота.
-
🆔Ваш ID в боте: <code>{user_id}</code>
"""

    elif lang == "kiril":
        text = f"""
📚<b>Ботни ишлатиш бўйича қўлланма : </b>
-
🔍<b>Аниме Қидириш</b> - Ботда мавжуд бўлган анимеларни қидириш учун ишлатилади.
🔍<b>Драма Қидириш</b> - Ботда мавжуд бўлган драмаларни қидириш учун ишлатилади.
💸<b>Реклама</b>  - бот администраторлари билан реклама ёки ҳомийлик юзасидан алоқага чиқиш.
🏙<b>Расм Орқали Аниме Қидириш</b>  - Номини топа олмайотган анимеингизни расм орқали топиб беради.
📓<b>Рўйхат</b>  - Ботга жойланган Аниме ва Драмалар рўйхати.
-
🆔Ботдаги IDингиз : <code>{user_id}</code>
"""

    return text

def act_12_lang(lang):
    if lang == "uz":
        text = f"""
<b>📌Reklama va homiylik masalasida admin bilan bog'laning</b>
💬<i>Batafsil: @{ads_manager_username}</i>
"""
        
    elif lang == "ru":
        text = f"""
<b>📌Свяжитесь с администратором по вопросам рекламы и спонсорства</b>
💬<i>Подробнее: @{ads_manager_username}</i>
"""
        
    elif lang == "kiril":
        text = f"""
<b>📌Реклама ва ҳомийлик масаласида администратор билан боғланинг</b>
💬<i>Батафсил: @{ads_manager_username}</i>
"""
        
    return text

def act_13_lang(lang):
    if lang == "uz":
        text = f"🔸<b>Animelar ro'yxati</b>"
        
    elif lang == "ru":
        text = f"<b>🔸Список аниме</b>"
        
    elif lang == "kiril":
        text = f"<b>🔸Анимелар рўйхати</b>"
        
    return text

def act_14_lang(lang):
    if lang == "uz":
        text = f"🔹<b>Dramalar ro'yxati</b>"
        
    elif lang == "ru":
        text = f"<b>🔹Список дорам</b>"
        
    elif lang == "kiril":
        text = f"<b>🔹Драмалар рўйхати</b>"
        
    return text

def act_15_lang(lang, name, episode_num):
    if lang == "uz":
        text = f"""
<b>{name}</b>
<i>{episode_num} - qism</i>
"""
        
    elif lang == "ru":
        text = f"""
<b>{name}</b>
<i>{episode_num} - серия</i>
"""
        
    elif lang == "kiril":
        text = f"""
<b>{name}</b>
<i>{episode_num} - қисм</i>
"""
        
    return text

def act_16_lang(lang):
    if lang == "uz":
        text = f"📌Siz hozir shu qismni tomosha qilmoqdasiz !"
        
    elif lang == "ru":
        text = f"📌Вы сейчас смотрите эту серию!"
        
    elif lang == "kiril":
        text = f"📌Сиз ҳозир шу қисмни томоша қилаётгансиз!"
        
    return text

def act_17_lang(lang):
    if lang == "uz":
        text = f"<b>📚Kerakli animeni tanlang :</b>"
        
    elif lang == "ru":
        text = f"<b>📚Выберите нужное аниме:</b>"
        
    elif lang == "kiril":
        text = f"<b>📚Керакли анимени танланг :</b>"
        
    return text

def act_18_lang(lang, name):
    if lang == "uz":
        text = f"<i>'{name}'</i> <b>nomli anime topilmadi☹️</b>"
        
    elif lang == "ru":
        text = f"<i>'{name}'</i> <b>аниме не найдено☹️</b>"
        
    elif lang == "kiril":
        text = f"<i>'{name}'</i> <b>номли аниме топилмади☹️</b>"
        
    return text

def act_19_lang(lang):
    if lang == "uz":
        text = f"<b>⚠️Siz yuborgan kodga tegishli hech narsa topilmadi. Qayta urinib ko'ring</b>"
        
    elif lang == "ru":
        text = f"<b>⚠️По вашему коду ничего не найдено. Пожалуйста, попробуйте снова</b>"
        
    elif lang == "kiril":
        text = f"<b>⚠️Сиз юборган кодга тегишли ҳеч нарса топилмади. Қайта уриниб кўринг</b>"
        
    return text

def act_20_lang(lang):
    if lang == "uz":
        text = "<b>⚠️Iltimos, kod yuboring</b>"
        
    elif lang == "ru":
        text = "<b>⚠️Пожалуйста, отправьте код</b>"
        
    elif lang == "kiril":
        text = "<b>⚠️Илтимос, код юборинг</b>"
        
    return text

def act_21_lang(lang):
    if lang == "uz":
        text = "<b>✨Quyidagi natijalar siz qidirgan anime bo'lishi mumkin:</b>\n\n"
        
    elif lang == "ru":
        text = "<b>✨Вот результаты, которые могут быть похожи на аниме, которое вы искали:</b>\n\n"
        
    elif lang == "kiril":
        text = "<b>✨Қуйидаги натижалар сиз қидирган аниме бўлиши мумкин:</b>\n\n"
        
    return text

def act_22_lang(lang):
    if lang == "uz":
        text = "<b>🔍Anime qidirilmoqda . . .</b>"
        
    elif lang == "ru":
        text = "<b>🔍Аниме ищется . . .</b>"
        
    elif lang == "kiril":
        text = "<b>🔍Аниме қидирилмоқда . . .</b>"
        
    return text

def act_23_lang(lang):
    if lang == "uz":
        text = "⚠️<i>Siz yuborgan rasm bo'yicha hech qanday anime topilmadi. Iltimos animening boshqa kadrlari rasmini yuborib ko'ring</i>"
        
    elif lang == "ru":
        text = "<b>⚠️По отправленной вами картинке не найдено аниме. Пожалуйста, отправьте другие кадры аниме.</b>"
        
    elif lang == "kiril":
        text = "<b>⚠️Сиз юборган расм бўйича ҳеч қандай аниме топилмади. Илтимос, анименинг бошқа кадрларидан расм юбориб кўринг.</b>"
        
    return text

def act_24_lang(lang):
    if lang == "uz":
        text = ["🆔Kod orqali qidiruv", "🔍Anime Qidiruv",
                "🔍Drama Qidiruv", "🏙Rasm Orqali Anime Qidiruv",
                "📚Qo'llanma", "💸Reklama", "📓Ro'yxat", "💬Til"]
        
    elif lang == "ru":
        text = ["🆔Поиск по коду", "🔍Поиск аниме",
                "🔍Поиск дорамы", "🏙Поиск аниме по картинке",
                "📚Руководство", "💸Реклама", "📓Список", "💬Язык"]
        
    elif lang == "kiril":
        text = ["🆔Код орқали қидириш", "🔍Аниме қидириш",
                "🔍Драма қидириш", "🏙Расм орқали аниме қидириш",
                "📚Қўлланма", "💸Реклама", "📓Рўйхат", "💬Тил"]
        
    return text

def act_25_lang(lang):
    if lang == "uz":
        text = "🔙Ortga"
        
    elif lang == "ru":
        text = "🔙Назад"
        
    elif lang == "kiril":
        text = "🔙Ортга"
        
    return text

def act_26_lang(lang):
    if lang == "uz":
        text = ["▶️Tomosha qilish", "🔙Ortga"]
        
    elif lang == "ru":
        text = ["▶️Смотреть", "🔙Назад"]
        
    elif lang == "kiril":
        text = ["▶️Томоша қилиш", "🔙Ортга"]
        
    return text

def act_27_lang(lang):
    if lang == "uz":
        text = ["⏪Oldingi", "Keyingi⏩", "🔙Ortga"]
        
    elif lang == "ru":
        text = ["⏪Предыдущее", "Следующее⏩", "🔙Назад"]
        
    elif lang == "kiril":
        text = ["⏪Олдинги", "Кейинги⏩", "🔙Ортга"]
        
    return text

def act_28_lang(lang):
    if lang == "uz":
        text = "♻️Tekshirish"
        
    elif lang == "ru":
        text = "♻️Проверить"
        
    elif lang == "kiril":
        text = "♻️Текшириш"
        
    return text

def act_29_lang(lang):
    if lang == "uz":
        text = "<b>♻️Bot tilini o'zgartirish :</b>"
        
    elif lang == "ru":
        text = "<b>♻️Изменить язык бота :</b>"
        
    elif lang == "kiril":
        text = "<b>♻️Бот тилини ўзгартириш :</b>"
        
    return text
