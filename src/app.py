import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)
#به بات توکن وصل بشه
print('bot created ...')
#------------------start
@bot.message_handler(commands=['start'])
#اگر روی این بزنی چ عملکردی داشته باشه
def say_hello(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn1 = telebot.types.KeyboardButton("Search🔍")
    btn2 = telebot.types.KeyboardButton("Popular⭐")
    btn3 = telebot.types.KeyboardButton("Help❗")

    markup.add(btn1)
    markup.add(btn2,btn3)

    bot.send_message(message.chat.id, text='به بات api خوش امدین',
                     reply_markup=markup)
#قبلی و نوشتی این پیام و تو بات تلگرام نشون میده


#----------------------help
@bot.message_handler(commands=['help', 'contact'])
def support(message):
    markup = telebot.types.ReplyKeyboardRemove()

    bot.send_message(
        message.chat.id,
        text='در صورت نیاز به پشتیبانی با 1554 تماس بگیرید',
        reply_markup=markup
)

#------------------botton
@bot.message_handler(commands=['news'])
def show_news(message):

    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    btn1 = telebot.types.InlineKeyboardButton(text='اخبار ورزشی', url='https://varzesh3.com')

    btn2 = telebot.types.InlineKeyboardButton(text='اخبار اقتصادی', url = 'https://entekhab.ir')

    markup.add(btn1, btn2)

    bot.send_message(message.chat.id, ' یکی از گزینه های زیر را انتخاب کنید', reply_markup=markup)
#------------------botton
@bot. message_handler(commands=['menu'])
def show_menu(message):
       
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn1 = telebot.types.KeyboardButton(text=' تماس با ما')
    btn2 = telebot.types.KeyboardButton(text=' درباره ما')
    btn3 = telebot.types.KeyboardButton(text=' بازگشت ')

    markup.add(btn1)
    markup.add(btn2, btn3)

    bot.send_message(message.chat.id, ' یکی از گزینه های زیر را انتخاب کنید', reply_markup=markup) 

@bot.message_handler(commands=['movie'])
def show_msg(message):
    msg = bot.send_message(message.chat.id, 'نام فیلم را وارد کنید')
    bot.register_next_step_handler(msg, show_movie_info)

def show_movie_info(message):
    movie_name = message.text

    try: 

        result = app_api.get_movie_by_name(movie_name)
        if result == "ERROR":
            bot.send_message(message.chat.id,"movie not found")
            return
        markup = telebot.types.InlineKeyboardMarkup()

        btn = telebot.types.InlineKeyboardButton(
            text=f"{result[0]} ({result[1]})",
            callback_data=movie_name
        )
        markup.add(btn)
        bot.send_message(
            message.chat.id,
            "select movie",
            reply_markup=markup
    )
    except:
        bot.send_message(
            message.chat.id,
            "ERROR!"
        )

    #info = f'title:{result[0]}/year:{result[1]}'
    #
    # bot.send_message(message.chat.id,info)

@bot.callback_query_handler(func=lambda call:True)
def callback(call):

    try:

        result = app_api.get_movie_by_name(call.data)

        if result == "ERROR":
            bot.send_message(call.message.chat.id, "Movie Not Found")
            return
        text = f"""
Title : {result[0]}

year : {result[1]}

genres : {result[2]}
"""   
        bot.send_message(
            call.message.chat.id,
            text
        ) 
    except:
        bot.send_message(
            call.message.chat.id,
            "ERROR!"
        ) 

#menuاگر یکی از این بالایی ها و انتخاب کردیم چ اتفاقی بیوفته /کد پایین
@bot.message_handler(func=lambda message:True)
def answer_to_other_msg(message):

    if message.text == "Search🔍":
        show_msg(message)

    elif message.text == "Popular⭐":

        try:

            result = app_api.get_random_movie()

            if result == "ERROR":
                bot.send_message(message.chat.id, "ERROR")
                return

            text = f"""
Title : {result[0]}

Year : {result[1]}

Director : {result[2]}

Actors : {result[3]}
"""

            bot.send_message(message.chat.id, text)

        except:
            bot.send_message(message.chat.id, "ERROR!")

    elif message.text == "Help❗":

        markup = telebot.types.ReplyKeyboardRemove()

        bot.send_message(
            message.chat.id,
            "برای جستجوی فیلم روی Search بزنید و نام فیلم را وارد کنید.",
            reply_markup=markup
        )


    if message.text == 'تماس با ما':
        email = 'support@gmail.com'
        mobile = '09106344741'
        info = f'email:{email} / mobile: {mobile}'
        bot.send_message(message.chat.id,
                         text=info)
        
    elif message.text == 'درباره ما':
        bot.send_message(message.chat.id,
                         text='ما ی گروه اموزشی با 20 سال سابقه هستیم')
        
    elif message.text == 'بازگشت':
        markup = telebot.types.ReplyKeyboardRemove()

        bot.send_message(message.chat.id,'بازگشت به صفحه اصلی',
                         reply_markup=markup)
    
        
if __name__=='__main__':
    bot.infinity_polling()
   # ربات و دایم روشن نگه میداره


