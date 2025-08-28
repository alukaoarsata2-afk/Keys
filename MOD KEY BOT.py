import telebot
import time
import json

# @DX4_CHEATS # Replace YOUR_TOKEN with your bot token
bot = telebot.TeleBot('8498802833:AAFiHQDiAU_maD_2-eO3W7L7Zi-OJxHelb8')

# @DX4_CHEATS # Channel link to send to the user
channel_link = 'https://t.me/bgmipaidhackk9'

# @DX4_CHEATS # The single key to give to all users
key = 'Sendfeedback'

# @DX4_CHEATS # Mod link to send to the user
mod_link = 'https://t.me/bgmipaidhackk9'

# @DX4_CHEATS # File names to store the data
user_ids_file = 'user_ids.json'
user_credit_file = 'user_credit.json'

def load_data():
    try:
        with open(user_ids_file, 'r') as f:
            user_ids = set(json.load(f))
        with open(user_credit_file, 'r') as f:
            user_credit = json.load(f)
        return user_ids, user_credit
    except FileNotFoundError:
        return set(), {}

def save_data(user_ids, user_credit):
    with open(user_ids_file, 'w') as f:
        json.dump(list(user_ids), f)
    with open(user_credit_file, 'w') as f:
        json.dump(user_credit, f)

# @DX4_CHEATS # Load data when the bot starts
user_ids, user_credit = load_data()

# @DX4_CHEATS # List to store admin IDs
admin_ids = [1470983554]  # @DX4_CHEATS # Replace with your admin IDs

@bot.message_handler(commands=['start'])
def start(message):
    # @DX4_CHEATS # Add the user ID to the set
    user_ids.add(message.chat.id)
    save_data(user_ids, user_credit)
    # @DX4_CHEATS # Send the channel link to the user
    bot.send_message(message.chat.id, f'Welcome! Please join our channel: {@bgmipaidhackk9}')

@bot.message_handler(commands=['free_credit'])
def free_credit(message):
    # @DX4_CHEATS # Check if the user has already received credit points in the last 24 hours
    if message.chat.id in user_credit:
        if time.time() - user_credit[message.chat.id]['last_credit'] > 86400:
            # @DX4_CHEATS # Give 2 credit points to the user
            user_credit[message.chat.id]['credit'] += 2
            user_credit[message.chat.id]['last_credit'] = time.time()
            save_data(user_ids, user_credit)
            bot.send_message(message.chat.id, 'You have received 2 free credit points!')
        else:
            bot.send_message(message.chat.id, f'You can get free credit points in {int((user_credit[message.chat.id]["last_credit"] + 86400 - time.time()) / 60)} minutes.')
    else:
        # @DX4_CHEATS # Give 2 credit points to the user and store the time
        user_credit[message.chat.id] = {'credit': 2, 'last_credit': time.time()}
        save_data(user_ids, user_credit)
        bot.send_message(message.chat.id, 'You have received 2 free credit points!')

@bot.message_handler(commands=['getkey'])
def get_key(message):
    # @DX4_CHEATS # Check if the user has enough credit points
    if message.chat.id in user_credit:
        if user_credit[message.chat.id]['credit'] >= 1:
            # @DX4_CHEATS # Debit 1 credit point from the user
            user_credit[message.chat.id]['credit'] -= 1
            save_data(user_ids, user_credit)
            # @DX4_CHEATS # Give the key to the user
            bot.send_message(message.chat.id, f'Here is your free key: {key}')
        else:
            bot.send_message(message.chat.id, 'You do not have enough credit points. You can get free credit points by using the /free_credit command.')
    else:
        bot.send_message(message.chat.id, 'You do not have any credit points. You can get free credit points by using the /free_credit command.')

@bot.message_handler(commands=['mod'])
def mod(message):
    # @DX4_CHEATS # Send the mod link to the user
    bot.send_message(message.chat.id, f'Here is the mod link: {@bgmipaidhackk9}')

@bot.message_handler(commands=['broadcast'])
def broadcast(message):
    # @DX4_CHEATS # Check if the user is an admin
    if message.chat.id in admin_ids:
        # @DX4_CHEATS # Get the message to broadcast
        msg_text = message.text.split(' ', 1)
        if len(msg_text) > 1:
            msg = msg_text[1]
            # @DX4_CHEATS # Broadcast the message to all users
            for user_id in user_ids:
                bot.send_message(user_id, msg)
            bot.send_message(message.chat.id, 'Message broadcasted to all users!')
        else:
            bot.send_message(message.chat.id, 'Please provide a message to broadcast.')
    else:
        bot.send_message(message.chat.id, 'You are not authorized to use this command.')

bot.infinity_polling()