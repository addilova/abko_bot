from datetime import datetime
from config import CATEGORIES

class WarehouseReports:
    
    def __init__(self, database):
        self.db = database
    
    def generate_monthly_report(self, month, year):
        """Генерация месячного отчета"""
        # Получаем товары за месяц
        items = self.db.get_items_by_month(month, year)
        
        # Вычисляем статистику
        stats = self.calculate_monthly_stats(items)
        
        # Формируем отчет
        report = {
            'month':  month,
            'year': year,
            'items_added': items,
            'stats': stats,
            'generated_at': datetime. now().isoformat()
        }
        
        # Сохраняем отчет
        self.db.save_report(month, year, report)
        
        return report
    
    def calculate_monthly_stats(self, items):
        """Вычисление статистики за месяц"""
        stats = {
            'total_quantity': 0,
            'total_value': 0,
            'items_count': len(items),
            'by_category': {}
        }
        
        for item in items:
            stats['total_quantity'] += item['quantity']
            stats['total_value'] += item['total_value']
            
            category = item['category']
            if category not in stats['by_category']:
                stats['by_category'][category] = {
                    'items': 0,
                    'quantity':  0,
                    'value': 0
                }
            
            stats['by_category'][category]['items'] += 1
            stats['by_category'][category]['quantity'] += item['quantity']
            stats['by_category'][category]['value'] += item['total_value']
        
        return stats
    
    def format_report_message(self, report):
        """Форматирование отчета для отправки"""
        month_names = [
            'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
            'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь'
        ]
        
        month_name = month_names[report['month']]
        message = f"📊 *Отчет за {month_name} {report['year']}*\n\n"
        
        if report['stats']['items_count'] == 0:
            message += "📦 За этот месяц товары не добавлялись"
        else: 
            stats = report['stats']
            message += f"📈 *Статистика:*\n"
            message += f"• Добавлено товаров: *{stats['total_quantity']}*\n"
            message += f"• Количество позиций: *{stats['items_count']}*\n"
            message += f"• Общая стоимость: *{stats['total_value']:.2f}₽*\n\n"
            
            if stats['by_category']:
                message += f"📁 *По категориям:*\n"
                for category, data in stats['by_category']. items():
                    category_name = CATEGORIES. get(category, category)
                    message += f"{category_name}: {data['items']} поз., {data['value']:.2f}₽\n"
                message += "\n"
            
            # Показываем товары (до 5 штук)
            if len(report['items_added']) <= 5:
                message += f"📦 *Добавленные товары:*\n"
                for i, item in enumerate(report['items_added'], 1):
                    message += f"{i}. {item['name']} ({item['quantity']} шт., {item['total_value']}₽)\n"
            else:
                message += f"📦 *Примеры добавленных товаров:*\n"
                for i, item in enumerate(report['items_added'][:5], 1):
                    message += f"{i}. {item['name']} ({item['quantity']} шт. )\n"
                message += f"...  и ещё {len(report['items_added']) - 5} товаров\n"
        
        message += f"\n📅 Отчет создан: {datetime.now().strftime('%d.%m.%Y %H:%M')}"
        
        return message