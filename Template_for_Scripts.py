import os
import pypandoc

def save_rtf(filename: str, text: str):
    pypandoc.convert_text(
        text,
        'rtf',
        format='md',
        outputfile=f"D:/Мультики/Сценарии/{filename}",
        extra_args=['--standalone']
    )

# ----- НАСТРОЙКИ -----
# Папка, где хранятся сценарии
SCRIPTS_FOLDER = "D:\Мультики\Сценарии" # можно поменять путь
TOTAL_EPISODES = 20                     # сколько серий планируется
# ----------------------

SCENARIO_TEMPLATE = """НАЗВАНИЕ СЕРИИ: {episode_name}

Автор: Даниил

Версия: Черновик 1

Дата: 

ЛОГЛАЙН:
Короткое описание серии одним предложением.

ЦЕЛЬ СЕРИИ:
Эмоциональная цель:
Научная цель:

СТРУКТУРА:
1. Завязка —
2. Развитие —
3. Кульминация —
4. Развязка —


СЦЕНА 1. ЛОКАЦИЯ — ВРЕМЯ

ACTION:
(Опиши, что происходит, видно ли солнце, настроение, действия персонажей.)

ДИАЛОГИ:

ПЕРСОНАЖ:
    (реплика)


СЦЕНА 2. ЛОКАЦИЯ — ВРЕМЯ

ACTION:
...

ДИАЛОГИ:
...


ФИНАЛ:
Какой вывод делает герой?

НАУЧНАЯ СПРАВКА:
Короткое научное объяснение для художников.

ПЕРСОНАЖИ В ЭПИЗОДЕ:
- Альберт
- (добавить нужных)

ПРЕДМЕТЫ:
- 

ШУМЫ:
-

МУЗЫКА:
-
"""

def main():
    print("Проверяю папку…")

    files = os.listdir(SCRIPTS_FOLDER)

    # Ищем файлы вида "Сценарий для X серии"
    existing = []
    for f in files:
        if f.startswith("Сценарий для") and "серии" in f:
            try:
                num = int(f.split("для")[1].split("серии")[0].strip())
                existing.append(num)
            except:
                pass

    existing = sorted(existing)

    print("\nНайденные сценарии:")
    if existing:
        for e in existing:
            print(f" - Серия {e}")
    else:
        print("Нет готовых сценариев.")

    # Определяем, какие серии отсутствуют
    missing = [i for i in range(1, TOTAL_EPISODES + 1) if i not in existing]

    print("\nОтсутствующие сценарии:")
    for m in missing:
        print(f" - Серия {m}")

    # Создаём шаблоны
    print("\nСоздаю шаблоны…")
    for m in missing:
        filename = f"Сценарий для {m} серии.rtf"
        save_rtf(filename, SCENARIO_TEMPLATE.format(episode_name=f"{m}-я серия"))
        print(f"Создан файл: {filename}")

    print("\nГотово!")

if __name__ == "__main__":
    main()
