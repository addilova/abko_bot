import sqlite3
import json
import os
from datetime import datetime
from config import DATABASE_PATH, logger

class WarehouseDatabase:
    def __init__(self):
        self.db_path = DATABASE_PATH
        self. init_database()
    
    def init_database(self):
        """Инициализация базы данных"""
        # Создаем папку если не существует
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn. cursor()
            
            # Таблица товаров
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    price REAL NOT NULL,
                    category TEXT NOT NULL,
                    total_value REAL NOT NULL,
                    date_added TEXT NOT NULL,
                    added_by INTEGER NOT NULL
                )
            ''')
            
            # Таблица отчетов
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS reports (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    month INTEGER NOT NULL,
                    year INTEGER NOT NULL,
                    report_data TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            ''')
            
            conn.commit()
            logger.info("✅ База данных инициализирована")
    
    def add_item(self, name, quantity, price, category, added_by):
        """Добавить товар"""
        total_value = quantity * price
        date_added = datetime. now().isoformat()
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO items (name, quantity, price, category, total_value, date_added, added_by)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (name, quantity, price, category, total_value, date_added, added_by))
            
            item_id = cursor. lastrowid
            conn.commit()
            
            logger.info(f"✅ Добавлен товар: {name} (ID: {item_id})")
            return {
                'id': item_id,
                'name':  name,
                'quantity': quantity,
                'price': price,
                'category': category,
                'total_value':  total_value,
                'date_added': date_added,
                'added_by': added_by
            }
    
    def get_all_items(self):
        """Получить все товары"""
        with sqlite3.connect(self. db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, name, quantity, price, category, total_value, date_added, added_by
                FROM items ORDER BY date_added DESC
            ''')
            
            items = []
            for row in cursor.fetchall():
                items.append({
                    'id': row[0],
                    'name': row[1],
                    'quantity': row[2],
                    'price': row[3],
                    'category': row[4],
                    'total_value': row[5],
                    'date_added': row[6],
                    'added_by':  row[7]
                })
            
            return items
    
    def get_item_by_id(self, item_id):
        """Получить товар по ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, name, quantity, price, category, total_value, date_added, added_by
                FROM items WHERE id = ?
            ''', (item_id,))
            
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'name': row[1],
                    'quantity': row[2],
                    'price': row[3],
                    'category': row[4],
                    'total_value': row[5],
                    'date_added':  row[6],
                    'added_by': row[7]
                }
            return None
    
    def delete_item(self, item_id):
        """Удалить товар"""
        item = self.get_item_by_id(item_id)
        if not item:
            return None
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn. cursor()
            cursor.execute('DELETE FROM items WHERE id = ? ', (item_id,))
            conn.commit()
            
            logger.info(f"🗑 Удален товар: {item['name']} (ID: {item_id})")
            return item
    
    def search_items(self, query):
        """Поиск товаров"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, name, quantity, price, category, total_value, date_added, added_by
                FROM items WHERE name LIKE ? ORDER BY date_added DESC
            ''', (f'%{query}%',))
            
            items = []
            for row in cursor.fetchall():
                items.append({
                    'id': row[0],
                    'name': row[1],
                    'quantity': row[2],
                    'price': row[3],
                    'category': row[4],
                    'total_value': row[5],
                    'date_added': row[6],
                    'added_by':  row[7]
                })
            
            return items
    
    def get_stats(self):
        """Получить статистику"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Общая статистика
            cursor.execute('''
                SELECT 
                    COUNT(*) as unique_items,
                    SUM(quantity) as total_quantity,
                    SUM(total_value) as total_value
                FROM items
            ''')
            
            row = cursor.fetchone()
            stats = {
                'unique_items': row[0] or 0,
                'total_quantity':  row[1] or 0,
                'total_value':  row[2] or 0,
                'by_category': {}
            }
            
            # Статистика по категориям
            cursor.execute('''
                SELECT 
                    category,
                    COUNT(*) as items_count,
                    SUM(quantity) as total_quantity,
                    SUM(total_value) as total_value
                FROM items GROUP BY category
            ''')
            
            for row in cursor.fetchall():
                stats['by_category'][row[0]] = {
                    'items': row[1],
                    'quantity': row[2],
                    'value': row[3]
                }
            
            return stats
    
    def get_items_by_month(self, month, year):
        """Получить товары за месяц"""
        start_date = f"{year}-{month+1:02d}-01"
        if month == 11:  # Декабрь
            end_date = f"{year+1}-01-01"
        else:
            end_date = f"{year}-{month+2:02d}-01"
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, name, quantity, price, category, total_value, date_added, added_by
                FROM items 
                WHERE date_added >= ? AND date_added < ?
                ORDER BY date_added DESC
            ''', (start_date, end_date))
            
            items = []
            for row in cursor.fetchall():
                items. append({
                    'id': row[0],
                    'name': row[1],
                    'quantity': row[2],
                    'price': row[3],
                    'category': row[4],
                    'total_value':  row[5],
                    'date_added': row[6],
                    'added_by': row[7]
                })
            
            return items
    
    def save_report(self, month, year, report_data):
        """Сохранить отчет"""
        created_at = datetime. now().isoformat()
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Удаляем старый отчет если есть
            cursor. execute('''
                DELETE FROM reports WHERE month = ?  AND year = ? 
            ''', (month, year))
            
            # Сохраняем новый отчет
            cursor.execute('''
                INSERT INTO reports (month, year, report_data, created_at)
                VALUES (?, ?, ?, ?)
            ''', (month, year, json.dumps(report_data), created_at))
            
            conn.commit()