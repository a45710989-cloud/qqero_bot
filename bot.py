import telebot
from telebot import types

# ضع توكن البوت الخاص بك هنا بين العلامتين
TOKEN ='8730075347:AAET7H1WTEhJT26ONEhnMXEk5cSQoW688'
bot = telebot.TeleBot(TOKEN)

# أمر البداية /start (يعرض رسالة الترحيب والأزرار الشفافة التي طلبتها)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "◟ : أهلا بك في بوت كارينا\n"
        "◟ : لحماية المجموعات من التفليش\n"
        "◟ : يمكنك تفعيل البوت كالاتي :\n"
        "◟ : اضف البوت وارفعه مشرف في مجموعتك\n"
        "◟ : ارسل { تفعيل } ليتم تفعيل المجموعه\n"
        "◟ : يوزر البوت ← {@hskdndbbot}"
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    
    # الأزرار الشفافة مطابقة للصورة تماماً
    btn1 = types.InlineKeyboardButton("اضفني لمجموعتك", url="https://t.me/hskdndbbot?startgroup=true")
    btn2 = types.InlineKeyboardButton("قناه البوت", url="https://t.me/your_channel")
    markup.add(btn1, btn2)
    
    btn3 = types.InlineKeyboardButton("لتنصيب بوت", url="https://t.me/your_username") 
    btn4 = types.InlineKeyboardButton("المطور", url="https://t.me/your_username")
    markup.add(btn3, btn4)
    
    btn5 = types.InlineKeyboardButton("اوامر الاعضاء", callback_data="member_commands")
    markup.add(btn5)
    
    btn6 = types.InlineKeyboardButton("MERO SOURCE ™ ®", url="https://t.me/your_channel")
    markup.add(btn6)

    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# أمر /id أو /ايدي (لعرض معلومات المستخدم)
@bot.message_handler(commands=['start', 'id', 'ايدي'])
def show_user_info(message):
    user = message.from_user
    user_id = user.id
    username = f"@{user.username}" if user.username else "لا يوجد"
    
    info_text = (
        f"💕 بـيـكـن خـاص 😽😂\n"
        f"🎟 ايديك 👈 {user_id}\n"
        f"🎭 يوزرك 👈 {username}\n"
        f"🌟 حسابك 👈 عادي\n"
        f"👨‍💻 رتبتك 👈 المميز\n"
        f"🚀 تفاعلك 👈 عفيه اتفاعل 😽\n"
        f"💌 رسائلك 👈 0\n"
        f"📧 تعديلاتك 👈 0\n"
        f"💰 نقودك 👈 0\n"
        f"👥 جهاتك 👈 0\n"
        f"🏀 عدد صورك 👈 0\n"
        f"🎗 بايو 👈 \"عزّة النفس تنبض بالوفا، ومن يعرف قدرنا نغليه\"\n"
        f"🦅✨"
    )
    
    bot.reply_to(message, info_text)

# التفاعل عند الضغط على زر "اوامر الاعضاء"
@bot.callback_query_handler(func=lambda call: call.data == "member_commands")
def callback_query(call):
    bot.answer_callback_query(call.id, "قائمة الأوامر:")
    bot.send_message(call.message.chat.id, "📜 استخدم أمر /id أو /ايدي لعرض معلوماتك الشخصية.")

# تشغيل البوت
bot.infinity_polling()
