import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)
#به بات توکن وصل بشه
print('bot created ...')

@bot.message_handler(commands=['media'])
def show_media(message):
    markup = telebot.types.InlineKeyboardMarkup()
    btn1 = telebot.types.InlineKeyboardButton('نمایش تصویر', callback_data='photo')
    btn2 = telebot.types.InlineKeyboardButton('نمایش ویدیو', callback_data='video')
    btn3 = telebot.types.InlineKeyboardButton('موزیک', callback_data='audio')
    btn4 = telebot.types.InlineKeyboardButton('نمایش فایل',callback_data='file')

    markup.add(btn1,btn2,btn3,btn4)

    bot.send_message(message.chat.id, text='یکی از گزینه های زیر را انتخاب کنید',
                     reply_markup=markup)
@bot.callback_query_handler(func=lambda call:True)
def callback_handler(call):
    call_id = call.message.chat.id 
    if call.data == 'photo':
        with open(r'media\IMG-20171006-WA0000.jpg', 'rb')as photo:
            bot.send_photo(call_id, photo, caption='این تصویر لوکال است')

    elif call.data == 'video':
        bot.send_video(call_id, 
                       video='https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4', 
                       caption='این ویدیو بصورت انلاین اپلود میشود')
    elif call.data == 'audio':
        with open(r'media\music.mp3', 'rb') as audio:
        bot.send_audio(call_id,audio, caption='موزیک')

    elif call.data == 'file':
        with open(r'media\book.pdf', 'rb') as file:
            bot.send_document(
                call_id,
                file,
                caption="فایل پی دی اف"
            )
        with open(r'media\project.zip', 'rb') as file:
            bot.send_document(call_id, file, caption='فایل پروژه')

if __name__=='__main__':
    bot.infinity_polling()
