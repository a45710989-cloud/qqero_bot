import telebot

TOKEN ='8730075347:AAETT7H1WTEHjT26ONEhnEMxEkScSQ0W688'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! البوت يعمل الآن بنجاح 🚀")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"أنت قلت: {message.text}")
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

@bot.message_handler(commands=['ايدي', 'id'])
def send_id(message):
    user = message.from_user
    user_id = user.id
    username = f"@{user.username}" if user.username else "لا يوجد"
    
    # جلب عدد صور المستخدم الشخصية
    photos = bot.get_user_profile_photos(user_id)
    photos_count = photos.total_count if photos else 0

    # النص بالتنسيق المطلوب مع الأيقونات والأسهم
    text = (
        f"بـيـكـن خـاص 😽😉\n"
        f"🎟 ايديك 👈 `{user_id}`\n"
        f"🎭 يوزرك 👈 {username}\n"
        f"🌟 حسابك 👈 عادي\n"
        f"👨‍💻 رتبتك 👈 المميز\n"
        f"🚀 تفاعلك 👈 عفيه تفاعل 😽\n"
        f"💌 رسائلك 👈 204\n"
        f"📧 تعديلاتك 👈 0\n"
        f"💰 نقودك 👈 0\n"
        f"👥 جهاتك 👈 0\n"
        f"📸 عدد صورك 👈 {photos_count}\n"
        f"🎗 بايو 👈 \"عزّة النفس تنبض بالوفا، ومن يعرف قدرنا نغليه\"\n"
        f"🦅✨"
    )

    # الأزرار الشفافة أسفل الصورة (مطابقة للتي في صورتك)
    keyboard = InlineKeyboardMarkup()
    btn_name = InlineKeyboardButton(text=user.first_name, callback_data="user_name")
    btn_like = InlineKeyboardButton(text="❤️ 1", callback_data="like_btn")
    keyboard.row(btn_name, btn_like)

    # إرسال الصورة مع الكليشة والأزرار إذا وجدت، وإلا إرسالها نصاً
    if photos_count > 0:
        file_id = photos.photos[0][0].file_id
        bot.send_photo(message.chat.id, file_id, caption=text, parse_mode="Markdown", reply_markup=keyboard)
    else:
        bot.reply_to(message, text, parse_mode="Markdown", reply_markup=keyboard)

bot.infinity_polling()
