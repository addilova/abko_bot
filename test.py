print("🐍 Python 3.12.4 работает!")

# Проверим импорты
try:
    import telebot
    print("✅ telebot установлен")
except ImportError as e:
    print(f"❌ telebot не установлен: {e}")

try:
    from dotenv import load_dotenv
    print("✅ python-dotenv установлен")
except ImportError as e: 
    print(f"❌ python-dotenv не установлен: {e}")

# Проверим файл . env
import os
try:
    if os.path.exists('.env'):
        print("✅ Файл .env найден")
        with open('.env', 'r') as f:
            content = f.read()
            if 'BOT_TOKEN' in content:
                print("✅ BOT_TOKEN найден в .env")
            else:
                print("❌ BOT_TOKEN не найден в .env")
    else:
        print("❌ Файл .env не найден")
except Exception as e:
    print(f"❌ Ошибка с . env: {e}")

print("🏁 Тест завершен")