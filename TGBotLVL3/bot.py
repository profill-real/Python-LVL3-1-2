#!/usr/bin/python

# This is a simple echo bot using the decorator mechanism.
# It echoes any incoming text messages.

import telebot
import config
from random import choice

API_TOKEN = config.token

bot = telebot.TeleBot(API_TOKEN)

class Computer:

    def __init__(self, gpu:str, cpu:str, ram_amount:str, storage_amount:str):
        gpu = self.gpu
        cpu = self.cpu
        ram_amount = self.ram_amount
        storage_amount = self.ram_amount

    def turn_on(self):
        print("Компьютер включился.")

    def play(self):
        print("Компьютер включает игру.")

    def turn_off(self):
        print("Компьютер выключился")

    def info(self):
        print("Видеокарта: " + self.gpu + "; процессор: " + self.cpu + "; Кол-во оперативной памяти: " + self.ram_amount + "; Кол-во памяти на диске: " + self.storage_amount + ";")

# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am EchoBot.
I am here to echo your kind words back to you. Just say anything nice and I'll say the exact same thing to you!\
""")

@bot.message_handler(commands=['randomnumber'])
def coin_handler(message):
    number = choice(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
    bot.reply_to(message, number)

@bot.message_handler(commands=['pcspecs gpu cpu ram_amount storage_amount'])
def send_welcome(message):
    computer = Computer(gpu = telebot.util.extract_arguments(message.text)[0], cpu = telebot.util.extract_arguments(message.text)[1], ram_amount = telebot.util.extract_arguments(message.text)[2], storage_amount = telebot.util.extract_arguments(message.text)[3])
    bot.reply_to(message, computer.info())

# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()