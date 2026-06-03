# Дневник заметок
# Программа для создания и хранения заметок с автоматической датой в JSON-файле

import json                     # Модуль для работы с JSON (сохранение/загрузка данных)
from pathlib import Path        # Модуль для кроссплатформенной работы с путями к файлам
from datetime import datetime   # Модуль для работы с датой и временем

# Определяем путь к файлу данных (в папке data рядом с программой)
DATA_DIR = Path(__file__).parent / "data"   # Папка data в той же директории, что и программа
DATA_FILE = DATA_DIR / "notes.json"         # Файл notes.json внутри папки data


def ensure_data_dir():
    """Создаёт папку для данных, если её нет"""
    DATA_DIR.mkdir(exist_ok=True)   # mkdir создаёт папку, exist_ok=True - не выдаёт ошибку, если папка уже существует


def load_notes():
    """Загружает заметки из JSON-файла"""
    if not DATA_FILE.exists():      # Если файл не существует
        return []                   # Возвращаем пустой список
    
    with open(DATA_FILE, "r", encoding="utf-8") as f:   # Открываем файл в режиме чтения с кодировкой UTF-8
        try:
            notes = json.load(f)    # Загружаем данные из JSON-файла
            return notes if notes else []   # Если данные есть - возвращаем их, иначе пустой список
        except json.JSONDecodeError:        # Если файл повреждён или пустой
            return []                       # Возвращаем пустой список


def save_notes(notes):
    """Сохраняет заметки в JSON-файл"""
    ensure_data_dir()               # Создаём папку data (если её нет)
    with open(DATA_FILE, "w", encoding="utf-8") as f:   # Открываем файл в режиме записи
        json.dump(notes, f, ensure_ascii=False, indent=2)   # Сохраняем список заметок в JSON с отступами (красиво)


def create_note():
    """Создаёт новую заметку с автоматической датой"""
    print("\n--- Создание новой заметки ---")
    
    # Запрос заголовка
    title = input("Введите заголовок заметки: ").strip()   # .strip() удаляет пробелы по краям
    while not title:                                        # Если заголовок пустой
        title = input("Заголовок не может быть пустым. Введите заголовок: ").strip()
    
    # Запрос текста заметки
    content = input("Введите текст заметки: ").strip()
    while not content:                                      # Если текст пустой
        content = input("Текст заметки не может быть пустым. Введите текст: ").strip()
    
    # Получение текущей даты и времени
    now = datetime.now()                                    # Получаем текущие дату и время
    date_str = now.strftime("%d.%m.%Y")                     # Форматируем дату: ДД.ММ.ГГГГ
    datetime_str = now.strftime("%d.%m.%Y %H:%M:%S")        # Форматируем дату и время: ДД.ММ.ГГГГ ЧЧ:ММ:СС
    
    # Создание словаря с заметкой
    note = {
        "id": None,                     # ID будет присвоен позже (для удаления/редактирования, если понадобится)
        "title": title,                 # Заголовок заметки
        "content": content,             # Текст заметки
        "date": date_str,               # Дата (для поиска)
        "datetime": datetime_str,       # Полная дата и время (для отображения)
        "timestamp": now.timestamp()    # Числовой штамп времени (для сортировки)
    }
    
    # Загрузка существующих заметок
    notes = load_notes()
    
    # Присвоение нового ID (максимальный ID + 1, или 1 если заметок нет)
    if notes:
        max_id = max(note.get("id", 0) for note in notes)
        note["id"] = max_id + 1
    else:
        note["id"] = 1
    
    # Добавление новой заметки в список
    notes.append(note)
    
    # Сохранение обновлённого списка
    save_notes(notes)
    
    print(f"\n✅ Заметка успешно создана!")
    print(f"   ID: {note['id']}")
    print(f"   Дата и время: {datetime_str}\n")


def show_all_notes():
    """Показывает все заметки в красивом виде"""
    print("\n--- Все заметки ---")
    
    notes = load_notes()                # Загружаем заметки
    
    if not notes:                       # Если список заметок пуст
        print("Заметок пока нет. Создайте первую заметку!\n")
        return
    
    # Вывод статистики
    print(f"\n📊 Всего заметок: {len(notes)}")
    print("=" * 60)
    
    # Выводим заметки в порядке убывания даты (сначала новые)
    notes_sorted = sorted(notes, key=lambda x: x["timestamp"], reverse=True)
    
    for note in notes_sorted:
        print(f"\n📝 Заметка #{note['id']}")
        print(f"   📅 Дата: {note['datetime']}")
        print(f"   📌 Заголовок: {note['title']}")
        print(f"   📄 Текст: {note['content']}")
        print("-" * 40)
    
    print()


def find_notes_by_date():
    """Ищет заметки по дате (формат ДД.ММ.ГГГГ)"""
    print("\n--- Поиск заметок по дате ---")
    
    # Запрос даты у пользователя
    date_input = input("Введите дату для поиска (ДД.ММ.ГГГГ): ").strip()
    
    # Простая проверка формата даты (ДД.ММ.ГГГГ)
    parts = date_input.split(".")
    if len(parts) != 3 or len(parts[0]) != 2 or len(parts[1]) != 2 or len(parts[2]) != 4:
        print("❌ Ошибка! Используйте формат ДД.ММ.ГГГГ (например, 15.09.2024)\n")
        return
    
    # Проверка, что все части состоят из цифр
    if not (parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()):
        print("❌ Ошибка! Дата должна содержать только цифры и точки\n")
        return
    
    notes = load_notes()                # Загружаем заметки
    
    if not notes:                       # Если заметок нет
        print("Заметок пока нет.\n")
        return
    
    # Поиск заметок с совпадающей датой
    found_notes = [note for note in notes if note["date"] == date_input]
    
    if not found_notes:                 # Если ничего не найдено
        print(f"\n❌ Заметок за {date_input} не найдено.\n")
        return
    
    # Вывод найденных заметок
    print(f"\n🔍 Найдено заметок: {len(found_notes)}")
    print("=" * 60)
    
    for note in found_notes:
        print(f"\n📝 Заметка #{note['id']}")
        print(f"   🕐 Время: {note['datetime']}")
        print(f"   📌 Заголовок: {note['title']}")
        print(f"   📄 Текст: {note['content']}")
        print("-" * 40)
    
    print()


def show_menu():
    """Отображает главное меню"""
    print("=" * 50)
    print("        ДНЕВНИК ЗАМЕТОК")
    print("=" * 50)
    print("📌 Выберите действие:")
    print("   1. Создать новую заметку")
    print("   2. Показать все заметки")
    print("   3. Найти заметку по дате")
    print("   4. Выход")
    print("=" * 50)


def main():
    """Главная функция программы"""
    while True:                         # Бесконечный цикл (пока пользователь не выберет выход)
        show_menu()                     # Показываем меню
        choice = input("👉 Ваш выбор: ").strip()   # Запрашиваем выбор пользователя
        
        if choice == "1":               # Создание заметки
            create_note()
        elif choice == "2":             # Просмотр всех заметок
            show_all_notes()
        elif choice == "3":             # Поиск по дате
            find_notes_by_date()
        elif choice == "4":             # Выход
            print("\n👋 До свидания! Хорошего дня!")
            break
        else:                           # Неверный ввод
            print("❌ Ошибка! Введите число от 1 до 4.\n")


if __name__ == "__main__":              # Проверка: запущен ли файл как основная программа
    main()                              # Вызываем главную функциютр