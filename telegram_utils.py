import telegram

def send_telegram(photo_path="alert.png"):
    try:
        my_token = "8285020711:AAHUrkwnyErAIrnyLPb_QXM3NirxNL5LHb8"
        bot = telegram.Bot(token=my_token)
        bot.send_photo(chat_id="2005606486", photo=open(photo_path, "rb"), caption="Có xâm nhập, nguy hiêm!")
    except Exception as ex:
        print("Can not send message telegram ", ex)

    print("Send sucess")