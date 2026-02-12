from aiogram.types import KeyboardButton,ReplyKeyboardMarkup

def act_2_btn():
    kb_list = [
        [KeyboardButton(text="➕Media Qo'shish"), KeyboardButton(text="➕Qism Qo'shish")],
        [KeyboardButton(text="✏️Media Tahrirlash"), KeyboardButton(text="✏️Qismni Tahrirlash")],
        [KeyboardButton(text="📊Statistika"), KeyboardButton(text="💬Xabar Yuborish")],
        [KeyboardButton(text="🔐Majburiy A'zo"), KeyboardButton(text="👔Admin Qo'shish")],
        [KeyboardButton(text="📤Post Qilish"), KeyboardButton(text="📤Qismni Post Qilish")],
        [KeyboardButton(text="‼️DIQQAT")],
    ]
    keyboard = ReplyKeyboardMarkup(keyboard=kb_list, resize_keyboard=True, one_time_keyboard=True)
    
    return keyboard