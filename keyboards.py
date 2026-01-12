from telebot import types

class WarehouseKeyboards:
    
    @staticmethod
    def get_main_keyboard():
        """Главная клавиатура"""
        keyboard = types.InlineKeyboardMarkup(row_width=2)
        
        keyboard.add(
            types.InlineKeyboardButton("➕ Добавить товар", callback_data="add_item"),
            types. InlineKeyboardButton("📋 Просмотр инвентаря", callback_data="view_inventory")
        )
        
        keyboard.add(
            types. InlineKeyboardButton("🔍 Поиск товаров", callback_data="search_items"),
            types.InlineKeyboardButton("🗑 Удалить товар", callback_data="delete_item")
        )
        
        keyboard.add(
            types. InlineKeyboardButton("📊 Статистика", callback_data="stats"),
            types.InlineKeyboardButton("📈 Месячный отчет", callback_data="monthly_report")
        )
        
        return keyboard
    
    @staticmethod
    def get_back_keyboard():
        """Кнопка назад"""
        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(types.InlineKeyboardButton("🔙 Назад в меню", callback_data="back_to_main"))
        return keyboard
    
    @staticmethod
    def get_inventory_keyboard(current_page, total_pages):
        """Клавиатура для инвентаря с пагинацией"""
        keyboard = types.InlineKeyboardMarkup()
        
        # Навигация по страницам
        if total_pages > 1:
            nav_buttons = []
            
            if current_page > 0:
                nav_buttons.append(
                    types.InlineKeyboardButton("⬅️", callback_data=f"inventory_page_{current_page-1}")
                )
            
            nav_buttons.append(
                types.InlineKeyboardButton(f"{current_page+1}/{total_pages}", callback_data="current_page")
            )
            
            if current_page < total_pages - 1:
                nav_buttons.append(
                    types. InlineKeyboardButton("➡️", callback_data=f"inventory_page_{current_page+1}")
                )
            
            keyboard.row(*nav_buttons)
        
        # Дополнительные кнопки
        keyboard.row(
            types. InlineKeyboardButton("📊 Статистика", callback_data="stats"),
            types.InlineKeyboardButton("🔍 Поиск", callback_data="search_items")
        )
        
        # Кнопка назад
        keyboard. add(types.InlineKeyboardButton("🔙 Назад в меню", callback_data="back_to_main"))
        
        return keyboard
    
    @staticmethod
    def get_delete_confirm_keyboard(item_id):
        """Подтверждение удаления"""
        keyboard = types.InlineKeyboardMarkup()
        
        keyboard.row(
            types. InlineKeyboardButton("✅ Да, удалить", callback_data=f"delete_confirm_{item_id}"),
            types. InlineKeyboardButton("❌ Отмена", callback_data="back_to_main")
        )
        
        return keyboard
    
    @staticmethod
    def get_report_keyboard(year):
        """Клавиатура для выбора месяца отчета"""
        keyboard = types.InlineKeyboardMarkup()
        
        months = [
            'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
            'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь'
        ]
        
        from datetime import datetime
        current_date = datetime.now()
        current_year = current_date.year
        current_month = current_date.month - 1  # 0-based
        
        # Месяцы по 3 в ряд
        for i in range(0, 12, 3):
            row_buttons = []
            for j in range(i, min(i + 3, 12)):
                # Показываем только прошедшие месяцы
                if year < current_year or (year == current_year and j <= current_month):
                    row_buttons.append(
                        types.InlineKeyboardButton(
                            months[j], 
                            callback_data=f"report_month_{j}_{year}"
                        )
                    )
            
            if row_buttons: 
                keyboard.row(*row_buttons)
        
        # Переключение года
        year_buttons = []
        if year > current_year - 2:
            year_buttons.append(
                types.InlineKeyboardButton(f"📅 {year-1}", callback_data=f"report_year_{year-1}")
            )
        
        year_buttons.append(
            types.InlineKeyboardButton(f"📅 {year} 📍", callback_data="current_year")
        )
        
        if year < current_year: 
            year_buttons.append(
                types.InlineKeyboardButton(f"📅 {year+1}", callback_data=f"report_year_{year+1}")
            )
        
        keyboard.row(*year_buttons)
        
        # Кнопка назад
        keyboard. add(types.InlineKeyboardButton("🔙 Назад в меню", callback_data="back_to_main"))
        
        return keyboard