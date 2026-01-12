import os
from dotenv import load_dotenv

load_dotenv()

# Токен бота
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Настройки базы данных
DATABASE_PATH = 'data/warehouse.db'

# Категории товаров
CATEGORIES = {
    'electronics': '📱 Электроника',
    'clothing': '👕 Одежда',
    'food': '🍎 Продукты',
    'tools': '🔧 Инструменты',
    'other': '📦 Прочее'
}

# Настройки пагинации
ITEMS_PER_PAGE = 5

# Логирование
import logging
logging.basicConfig(
    level=logging. INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)