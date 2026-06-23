from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BG_DARK = RGBColor(0x2C, 0x3E, 0x50)
BG_LIGHT = RGBColor(0xF0, 0xF4, 0xF8)
ACCENT = RGBColor(0x29, 0x80, 0xB9)
GREEN = RGBColor(0x27, 0xAE, 0x60)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x2C, 0x3E, 0x50)
GRAY = RGBColor(0x55, 0x55, 0x55)


def add_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape(slide, left, top, width, height, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_text_box(slide, left, top, width, height, text, font_size=18,
                 bold=False, color=DARK, alignment=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.alignment = alignment
    return txBox


def add_multi_text(slide, left, top, width, height, lines, font_size=16,
                   color=DARK, spacing=1.3, bold_first=False):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_after = Pt(font_size * (spacing - 1))
        if bold_first and i == 0:
            p.font.bold = True
    return txBox


# --- Slide 1: Title ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_DARK)

add_text_box(slide, Inches(1), Inches(1.5), Inches(11), Inches(1.5),
             "Тренажёр логики", font_size=48, bold=True, color=WHITE,
             alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(3.5), Inches(11), Inches(1),
             "Интерактивное приложение для тренировки логического мышления",
             font_size=22, color=RGBColor(0xBD, 0xC3, 0xC7),
             alignment=PP_ALIGN.CENTER)

# --- Slide 2: О проекте ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_LIGHT)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), BG_DARK)
add_text_box(slide, Inches(0.5), Inches(0.15), Inches(12), Inches(0.9),
             "О проекте", font_size=36, bold=True, color=WHITE)

add_multi_text(slide, Inches(1), Inches(1.8), Inches(11), Inches(5), [
    "Название проекта: «Тренажёр логики» (Logic Trainer)",
    "",
    "Тип: Десктопное приложение на Python с графическим интерфейсом",
    "",
    "Библиотеки: tkinter (GUI), python-pptx (презентация), python-docx (отчёт)",
    "",
    "Суть: Пользователю предлагается 10 логических задач с выбором ответа",
    "или текстовым вводом. Программа проверяет правильность и выводит результат.",
    "",
    "Цель: Развитие логического мышления в интерактивной форме.",
], font_size=18, color=DARK, bold_first=True)

# --- Slide 3: Для кого ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_LIGHT)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), BG_DARK)
add_text_box(slide, Inches(0.5), Inches(0.15), Inches(12), Inches(0.9),
             "Целевая аудитория", font_size=36, bold=True, color=WHITE)

add_multi_text(slide, Inches(1), Inches(1.8), Inches(11), Inches(5), [
    "— Школьники и студенты (развитие логики, подготовка к олимпиадам)",
    "",
    "— Преподаватели (как учебное пособие на уроках информатики)",
    "",
    "— Все, кто хочет проверить и потренировать своё логическое мышление",
    "",
    "— Возраст: 12+ (задачи подобраны разного уровня сложности)",
], font_size=20, color=DARK)

# --- Slide 4: Как делалось ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_LIGHT)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), BG_DARK)
add_text_box(slide, Inches(0.5), Inches(0.15), Inches(12), Inches(0.9),
             "Процесс разработки", font_size=36, bold=True, color=WHITE)

add_multi_text(slide, Inches(0.8), Inches(1.8), Inches(11.5), Inches(5), [
    "1. Сбор требований — определение функционала и структуры приложения",
    "",
    "2. Проектирование — разработка архитектуры, выбор библиотек (tkinter)",
    "",
    "3. Написание кода — реализация GUI, логики проверки ответов, подсчёта очков",
    "",
    "4. Тестирование — проверка всех сценариев (правильный/неправильный ответ, пустой ввод)",
    "",
    "5. Создание документации — презентация и письменный отчёт",
    "",
    "6. Публикация — выгрузка исходного кода на GitHub",
], font_size=18, color=DARK)

# --- Slide 5: Скриншоты / Функционал ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_LIGHT)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), BG_DARK)
add_text_box(slide, Inches(0.5), Inches(0.15), Inches(12), Inches(0.9),
             "Функциональность", font_size=36, bold=True, color=WHITE)

features = [
    "10 логических задач разных типов (выбор / текстовый ввод)",
    "Проверка ответа с пояснением",
    "Прогресс-бар и счётчик правильных ответов",
    "Отображение результата в конце теста",
    "Возможность пройти тест заново",
    "Иконки, анимации, интуитивно понятный интерфейс",
]
add_multi_text(slide, Inches(0.8), Inches(1.8), Inches(11.5), Inches(5),
               [f"✅ {f}" for f in features], font_size=19, color=DARK)

# --- Slide 6: Проблемы ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_LIGHT)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), BG_DARK)
add_text_box(slide, Inches(0.5), Inches(0.15), Inches(12), Inches(0.9),
             "С какими проблемами столкнулась", font_size=36, bold=True, color=WHITE)

problems = [
    "1. Адаптация интерфейса под разные размеры окна — решила через фиксированные размеры",
    "2. Обработка краевых случаев (пустой ввод, отсутствие выбора) — добавила проверки",
    "3. Выбор подходящего типа вопросов (выбор vs ввод) — сделала гибридный формат",
    "4. Цветовая схема и читаемость — подобрала контрастные цвета, протестировала",
    "5. Сброс состояния при перезапуске — очистка всех переменных перед новой игрой",
]
add_multi_text(slide, Inches(0.8), Inches(1.8), Inches(11.5), Inches(5),
               problems, font_size=18, color=DARK)

# --- Slide 7: Стек технологий ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_LIGHT)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), BG_DARK)
add_text_box(slide, Inches(0.5), Inches(0.15), Inches(12), Inches(0.9),
             "Технологии", font_size=36, bold=True, color=WHITE)

techs = [
    ("Python 3", "Язык программирования"),
    ("tkinter", "Библиотека для графического интерфейса"),
    ("python-pptx", "Создание презентации"),
    ("python-docx", "Создание отчёта"),
    ("Git / GitHub", "Система контроля версий и хостинг"),
]
for i, (tech, desc) in enumerate(techs):
    y = Inches(1.8) + Inches(i * 1.0)
    shape = add_shape(slide, Inches(1), y, Inches(3.5), Inches(0.7), ACCENT)
    add_text_box(slide, Inches(1.2), y + Inches(0.08), Inches(3), Inches(0.55),
                 tech, font_size=20, bold=True, color=WHITE)
    add_text_box(slide, Inches(5), y + Inches(0.12), Inches(7), Inches(0.55),
                 desc, font_size=18, color=DARK)

# --- Slide 8: Спасибо ---
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BG_DARK)
add_text_box(slide, Inches(1), Inches(2.5), Inches(11), Inches(1.5),
             "Спасибо за внимание!", font_size=48, bold=True, color=WHITE,
             alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(4.2), Inches(11), Inches(1),
             "Исходный код: github.com/yourusername/logic-trainer",
             font_size=18, color=RGBColor(0xBD, 0xC3, 0xC7),
             alignment=PP_ALIGN.CENTER)

prs.save("C:\\здесь НЕЙРОСЕТЬ\\тренажёр_логики\\presentation.pptx")
print("Презентация создана: presentation.pptx")
