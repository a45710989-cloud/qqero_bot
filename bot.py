import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = '8730075347:AAETT7H1WTEhjT26ONEhnMXEkScSQOW688'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['ايدي', 'id'])
def send_id(message):
    user = message.from_user
    user_id = user.id
    username = f"@{user.username}" if user.username else "لا يوجد"
    
    # جلب صور المستخدم الشخصية
    photos = bot.get_user_profile_photos(user_id)
    photos_count = photos.total_count if photos else 0

    # قالب مصفر بالكامل (يبدأ من الصفر)
    text = (
        f"بـيـكـن خـاص 😽😉\n"
        f"🎟 ايديك 👈 `{user_id}`\n"
        f"🎭 يوزرك 👈 {username}\n"
        f"🌟 حسابك 👈 جديد\n"
        f"👨‍💻 رتبتك 👈 عضو\n"
        f"🚀 تفاعلك 👈 ميب\n"
        f"💌 رسائلك 👈 0\n"
        f"📧 تعديلاتك 👈 0\n"
        f"💰 نقودك 👈 0\n"
        f"👥 جهاتك 👈 0\n"
        f"📸 عدد صورك 👈 {photos_count}\n"
        f"🎗 بايو 👈 \"لا يوجد بايو\"\n"
        f"🦅✨"
    )

    # الأزرار الشفافة أسفل الرسالة
    keyboard = InlineKeyboardMarkup()
    btn_name = InlineKeyboardButton(text=user.first_name, callback_data="user_name")
    btn_like = InlineKeyboardButton(text="❤️ 0", callback_data="like_btn")
    keyboard.row(btn_name, btn_like)

    # إرسال الصورة مع النص إذا وجدت، وإلا إرسال النص فقط
    if photos_count > 0:
        file_id = photos.photos[0][0].file_id
        bot.send_photo(message.chat.id, file_id, caption=text, parse_mode="Markdown", reply_markup=keyboard)
    else:
        bot.reply_to(message, text, parse_mode="Markdown", reply_markup=keyboard)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"أنت قلت : {message.text}")

bot.infinity_polling()
