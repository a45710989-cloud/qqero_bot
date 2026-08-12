import telebot
from telebot import types

# التوكن الخاص ببوت راتب (تأكد من أنه التوكن الصحيح للبوت)
TOKEN ='8730075347:AAET7H1WTEhJT26ONEhnMXEk5cSQoW688'
bot = telebot.TeleBot(TOKEN)

# 1. أمر البداية /start (رسالة ترحيبية خاصة ببوت الرواتب مع أزرار شفافة)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "🌟 أهلاً بك في بوت رواتب اليومية 💸\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "💼 يختص هذا البوت بتنظيم وعرض الرواتب والمستحقات اليومية.\n"
        "📌 يرجى اختيار إحدى الخدمات من الأزرار أدناه للبدء:"
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    
    # الأزرار الشفافة البوت
    btn1 = types.InlineKeyboardButton("📋 استعلام عن الراتب", callback_data="check_salary")
    btn2 = types.InlineKeyboardButton("👤 معلوماتي الشخصية", callback_data="my_id")
    markup.add(btn1, btn2)
    
    btn3 = types.InlineKeyboardButton("📢 قناة الرواتب", url="https://t.me/your_channel")
    btn4 = types.InlineKeyboardButton("🛠 المطور", url="https://t.me/your_username")
    markup.add(btn3, btn4)

    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# 2. أمر /id أو /ايدي (لعرض معلومات المستخدم الشخصية)
@bot.message_handler(commands=['id', 'ايدي'])
def show_user_info(message):
    user = message.from_user
    user_id = user.id
    username = f"@{user.username}" if user.username else "لا يوجد"
    
    info_text = (
        f"📊 **بطاقة معلومات المستخدم**\n"
        f"━━━━━━━━━━━━━━━━━━━\n"
        f"🆔 الآيدي: `{user_id}`\n"
        f"🌐 المعرف: {username}\n"
        f"👤 الاسم: {user.first_name}\n"
        f"🏷 الحالة: مسجل في نظام الرواتب ✅\n"
        f"━━━━━━━━━━━━━━━━━━━"
    )
    
    bot.reply_to(message, info_text, parse_mode="Markdown")

# 3. التفاعل مع الأزرار الشفافة
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "check_salary":
        bot.answer_callback_query(call.id, "جاري التحقق من سجلك...")
        bot.send_message(call.message.chat.id, "💰 عذراً، لا توجد دفعات مالية مسجلة باسمك لهذا اليوم.")
    elif call.data == "my_id":
        bot.answer_callback_query(call.id, "عرض المعلومات...")
        # استدعاء دالة المعلومات مباشرة عند الضغط على الزر
        user = call.from_user
        user_id = user.id
        username = f"@{user.username}" if user.username else "لا يوجد"
        bot.send_message(call.message.chat.id, f"👤 ايديك: `{user_id}`\n🌐 يوزرك: {username}", parse_mode="Markdown")

# تشغيل البوت
bot.infinity_polling()
