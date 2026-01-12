print("🤖 Старт программы...")

try:
    print("📦 Импорт библиотек...")
    import telebot
    from dotenv import load_dotenv
    import os
    print("✅ Все библиотеки импортированы")
    
    print("🔧 Загрузка токена...")
    load_dotenv()
    TOKEN = os.getenv('BOT_TOKEN')
    print("✅ Токен загружен")
    
    print("🚀 Создание бота...")
    bot = telebot.TeleBot(TOKEN)
    print("✅ Бот создан")
    
    @bot.message_handler(commands=['start'])
    def start_command(message):
        print(f"👤 Команда /start от {message.from_user.first_name}")
        bot.reply_to(message, "🏭 Бот управления складом работает!")
    
    @bot.message_handler(commands=['help'])
    def help_command(message):
        help_text = """
🆘 Помощь:
/start - Запуск бота  
/add - Добавить товар (пример: iPhone,5,50000)
/list - Показать все товары
/help - Эта справка
        """
        bot. reply_to(message, help_text)
    
    # Простое хранение товаров
    items = []
    next_id = 1
    
    @bot.message_handler(commands=['add'])
    def add_command(message):
        bot.reply_to(message, "Введите данные товара:\nФормат: название,количество,цена\nПример: iPhone 14,5,85000")
    
    @bot.message_handler(commands=['list'])
    def list_command(message):
        if not items:
            bot.reply_to(message, "📦 Склад пустой")
            return
        
        text = "📋 Товары на складе:\n\n"
        for item in items:
            text += f"🆔 {item['id']} - {item['name']}\n"
            text += f"📊 Количество: {item['quantity']}\n"
            text += f"💰 Цена: {item['price']}₽\n"
            text += f"💳 Сумма: {item['total']}₽\n\n"
        
        bot. reply_to(message, text)
    
    @bot. message_handler(func=lambda message: True)
    def handle_message(message):
        global next_id
        text = message.text
        
        # Обработка добавления товара
        if ',' in text and len(text.split(',')) >= 3:
            try:
                parts = [part.strip() for part in text.split(',')]
                name = parts[0]
                quantity = int(parts[1])
                price = float(parts[2])
                
                item = {
                    'id': next_id,
                    'name': name,
                    'quantity': quantity,
                    'price': price,
                    'total': quantity * price
                }
                
                items.append(item)
                next_id += 1
                
                response = f"""
✅ Товар добавлен! 

📦 {item['name']}
🆔 ID: {item['id']}
📊 Количество: {item['quantity']}
💰 Цена:  {item['price']}₽
💳 Общая стоимость: {item['total']}₽
                """
                
                bot.reply_to(message, response)
                print(f"✅ Добавлен товар: {name}")
                
            except ValueError:
                bot.reply_to(message, "❌ Ошибка в данных.  Проверьте количество и цену")
            except Exception as e:
                bot.reply_to(message, f"❌ Ошибка: {e}")
        else:
            bot. reply_to(message, "Используйте /help для получения справки")
    
    print("🎯 Бот готов к работе!")
    print("🔗 Найдите вашего бота в Telegram")
    print("📱 Отправьте /start")
    print("⏹️ Для остановки:  Ctrl+C")
    print("-" * 50)
    
    # Запуск
    bot.polling(none_stop=True, interval=1, timeout=60)
    
except Exception as e:
    print(f"❌ ОШИБКА: {e}")
    import traceback
    traceback.print_exc()
    
print("🛑 Бот остановлен")