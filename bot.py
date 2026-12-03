import os
import threading
import time
from flask import Flask
import telebot
from telebot import types

# --- Налаштування ---
TOKEN = os.environ.get(
    'BOT_TOKEN', '8785665273:AAFikmkrKRnR9rYr4RoiSicvgDfGqz-VSeY'
)
ADMIN_ID = 1014079912  # Ваш особистий Telegram ID

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# Веб-сервер для утримання бота в активному стані (Keep-Alive)
@app.route('/')
def home():
    return 'Бот працює!'

def run_flask():
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

# --- Клавіатури Головного Та Вкладених Меню ---

def get_main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('📁 ГБ Фабули', '🚦 ПДР Фабули')
    markup.add('📜 Постанови/Накази')
    return markup

def get_gb_fabuly_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('⚖️ ст. 173-2', '🍻 ст. 178')
    markup.add('🚸 ст. 184', '🤪 ст. 173')
    markup.add('🚬 ст. 175-1')
    markup.add('🔙 Головне меню')
    return markup

def get_pdr_fabuly_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('🚗 ст. 122', '🚶 ст. 127')
    markup.add('🚗 ст. 124', '🔙 Головне меню')
    return markup

def get_art178_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('🍺 ч. 1 ст. 178 КУпАП', '🍻 ч. 2 ст. 178 КУпАП')
    markup.add('🍷 ч. 3 ст. 178 КУпАП', '🔙 Головне меню')
    return markup

def get_art122_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('🛑 Порушення вимог дорожніх знаків', '🅿️ Порушення правил зупинки')
    markup.add('🚘 Порушення правил стоянки', '♿️ Зупинка/стоянка для осіб з інвалідністю')
    markup.add('🔙 Головне меню')
    return markup

def get_art124_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('(п. 10.9) Рух заднім ходом', '(п. 8.7.3.е) червоний сигнал', '(п. 10.1) Початок руху', '(п. 10.1) Зміна напрямку руху', '(п. 10.2) Виїзд з прилеглої території', '(п. 10.3) Перестроювання')
    markup.add('(п. 10.4) Поворот ліворуч, або праворуч', '(п. 12.1 13.1) Безпечна швидкість та дистанція', '(п. 13.3) Недотримання безпечного інтервалу')
    markup.add('🔙 Головне меню')
    return markup

def get_smoking_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('🚬 ч. 1 ст. 175-1', '🚭 ч. 2 ст. 175-1')
    markup.add('🔙 Головне меню')
    return markup

def get_violence_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    markup.add('👶 Насильство відносно дитини / у присутності дитини')
    markup.add('🔙 Головне меню')
    return markup

def get_docs_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('⚖️ КУпАП', '⚖️ Кримінальний кодекс')
    markup.add('⚖️ Сімейний кодекс', '👮 ЗУ Про Національну поліцію')
    markup.add('🎓 ЗУ Про освіту', '🏫 ЗУ Про загальну середню освіту')
    markup.add('👶 ЗУ Про охорону дитинства', '🏛 Постанова № 684')
    markup.add('🏛 Постанова № 1245', '🏛 Постанова № 70', '🏛 Постанова № 1513')
    markup.add('📋 Наказ № 663', '📋 Наказ № 1646')
    markup.add('📋 Наказ № 685/1013', '📋 Наказ № 1395')
    markup.add('📋 Наказ № 1376', '📋 Наказ № 70', '📋 Наказ № 961')
    markup.add('🔙 Головне меню')
    return markup

# --- Основні обробники ---

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        f'Вітаю, {message.from_user.first_name}!\n'
        'Я ваш робочий помічник. Оберіть потрібний розділ меню нижче:',
        reply_markup=get_main_menu(),
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('Головне меню' in message.text or message.text == '/menu')
)
def back_to_main_menu(message):
    bot.send_message(
        message.chat.id, 'Повертаємось до головного меню:', reply_markup=get_main_menu()
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'ГБ Фабули' in message.text
)
def handle_gb_fabuly(message):
    bot.send_message(
        message.chat.id,
        '📁 **ГБ Фабули**\nОберіть статтю або розділ:',
        reply_markup=get_gb_fabuly_menu(),
        parse_mode='Markdown',
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'ПДР Фабули' in message.text
)
def handle_pdr_fabuly(message):
    bot.send_message(
        message.chat.id,
        '🚦 **ПДР Фабули**\nОберіть статтю:',
        reply_markup=get_pdr_fabuly_menu(),
        parse_mode='Markdown',
    )

# --- КУпАП: ст. 127 ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('127' in message.text or 'пішоходами' in message.text.lower())
)
def art127_info(message):
    text = (
        '🚶 **ПРИКЛАД ФАБУЛИ ЗА ч.1 ст. 127 КУпАП (Пішохід)**\n\n'
        '• 11.04.2023р. о 12 год. 00 хв. в м. Рівне по вул. Соборна 10 пішохід'
        ' рухався по проїзній частині (велосипедній доріжці), коли поруч знаходився'
        ' тротуар (пішохідна доріжка), чим порушив п.4.1 ПДР.\n\n'
        '• 11.04.2023р. о 22 год. 00 хв. в м. Рівне по вул. Соборна 10 пішохід'
        ' рухаючись по проїзній частині (узбіччі) в темну пору доби (в умовах'
        ' недостатньої видимості) не використовував світлоповертальні елементи та'
        ' був в одязі, який не має світлоповертальні елементи, чим порушив п.4.4'
        ' ПДР.\n\n'
        '• 11.04.2023р. о 22 год. 00 хв. в м. Рівне по вул. Соборна 10 пішохід'
        ' перейшов проїзну частину у невстановленому місці, а саме поза'
        ' пішохідним переходом, чим порушив п.4.7 ПДР.\n\n'
        '• 11.04.2023р. о 22 год. 00 хв. в м. Рівне по вул. Соборна 10 пішохід'
        ' раптово вийшов на проїзну частину не переконавшись у відсутності'
        ' транспортних засобів, що наближаються, перейшовши проїзну частину'
        ' безпосередньо перед транспортним засобом, чим порушив п.4.10 та п.4.14а'
        ' ПДР.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

# --- КУпАП: ст. 124 ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('124' in message.text or 'ст. 124 ПДР' in message.text)
    and 'рух заднім ходом' not in message.text.lower()
    and 'червоний сигнал' not in message.text.lower()
)
def art124_category_select(message):
    bot.send_message(
        message.chat.id,
        '🚘 **ст. 124 КУпАП — Порушення ПДР**\nОберіть категорію правопорушення:',
        reply_markup=get_art124_menu(),
        parse_mode='Markdown',
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'рух заднім ходом' in message.text.lower()
)
def art124_signs_info(message):
    text = (
      '**рух заднім ходом (ст. 124 КУпАП)**\n\n'
        'п. 10.9 01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг по вул. Січеславська в районі будинку №20,  водій Сидоренко  В.В.,'
        'керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, рухаючись заднім ходом, не переконався в тому, що він не створить небезпеки чи перешкод іншим учасникам руху'
        '(не звернувся за допомогою до інших осіб)  та скоїв наїзд на припаркований автомобіль «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, водій Петренко О.О.'
        'який стояв припаркований позаду нього. Внаслідок даної ДТП транспортні засоби отримали механічні пошкодження, чим спричинено матеріальні збитки.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'червоний сигнал' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
       '01.01.2020 року о 10 годині 00 хвилин в Покровському районі м. Кривий Ріг по вул. Степана Тільги в районі будинку №20 водій Іванов С.В. керуючи автомобілем'
        '«Mitsubishi Pajero» реєстраційний номер АЕ4444СМ виїхавши на регульоване перехрестя вул. Степана Тільги з вул. Стрельнікова на червоний забороняючий сигнал основного світлофора, скоїв зіткнення з автомобілем «Honda Jazz» реєстраційний'
        'номер АЕ2222ЕТ, під керуванням водія Сергієнко І.О., яка перетинала дане перехрестя по вул. Стрельнікова на  зелений дозволяючий сигнал світлофору з права на ліво за напрямком його руху.'
        'Внаслідок ДТП транспортні засоби отримали механічні пошкодження, чим завдано матеріальних збитки.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')


@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'початок руху' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
        '01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг по вул. Січеславська в районі будинку №20 водій Сидоренко  В.В., керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, перед початком руху не переконався в тому, що це'
        'буде безпечним і він своїми діями не створить перешкод або небезпеки іншим учасникам руху,  та розпочавши рух здійснив зіткнення з автомобілем «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, під керуванням водія Петренко О.О.,'
        'який рухався в попутному з ним напрямку прямо. Внаслідок ДТП транспортні засоби отримали механічні пошкодження, чим завдано матеріальних збитків.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'зміна напрямку руху' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
        '01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг по вул. Січеславська, в районі будинку №20, водій Сидоренко  В.В., керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, при зміні напрямку руху, а саме: виконуючи маневр'
        'повороту праворуч, не переконався в тому, що це буде безпечним і він своїми діями не створить перешкод або небезпеки іншим учасникам руху, та здійснив зіткнення з автомобілем «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, під керуванням'
        'водія Петренко О.О., який рухався в попутному напрямку прямо, праворуч від нього. Внаслідок ДТП транспортні засоби отримали механічні пошкодження, чим завдано матеріальних збитків.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'виїзд з прилеглої території' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
        '01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг по вул. Січеславська в районі будинку №20 водій Сидоренко  В.В., керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, при виїзді з дворової території будинку №20, не'
        'надав дорогу автомобілю «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, під керуванням водія Петренко О.О., який рухався по вул. Шевченка, та здіснив з ним'
        'зіткнення. Внаслідок ДТП транспортні засоби отримали механічні пошкодження, чим завдано матеріальних збитків.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'перестроювання' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
        '01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг по вул. Січеславська, в районі будинку №20, водій Сидоренко  В.В., керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, при виконанні маневру перестроювання, не надав'
        'дорогу автомобілю «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, під керуванням водія Петренко О.О., який рухався в попутному напрямку по тій смузі, на'
        'яку він мав намір перестроїтися, та скоїв з ним зіткнення. Внаслідок ДТП транспортні засоби отримали механічні пошкодження, чим завдано матеріальних збитків.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')
    
@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'поворот ліворуч, або праворуч' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
       '01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг на нерегульованому перехресті рівнозначних доріг вул. Січеславська з вул. Кресівська водій Сидоренко  В.В., керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, виконуючи маневр повороту ліворуч з вул. Січеславська на вулицю Кресівська, не'
       'зайняв відповідне крайнє положення на проїзній частині та скоїв зіткнення з автомобілем «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, під керуванням'
       'водія Петренко О.О., який рухався в попутному напрямку. Внаслідок даної ДТП транспортні засоби отримали механічні пошкодження, чим спричинено матеріальні збитки.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')  

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'безпечна швидкість та дистанція' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
        '01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг по вул. Січеславська, в районі будинку №20,  водій Сидоренко  В.В., керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, не врахував дорожню обстановку, не вибрав'
        'безпечної швидкості руху, щоб мати змогу постійно контролювати рух транспортного засобу та безпечно керувати ним, не дотримався безпечної дистанції та скоїв зіткнення з  автомобілем «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, під'
        'керуванням   водія  Петренко О.О., який зупинився (рухався) попереду нього. Внаслідок ДТП транспортні засоби отримали механічні пошкодження, чим завдано матеріальних збитків.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'недотримання безпечного інтервалу' in message.text.lower()
)
def art124_red_light_info(message):
    text = (
        '01.01.2020 о 10.00 в Покровському районі м. Кривий Ріг по вул. Січеславська, в районі будинку №20,  водій Сидоренко  В.В., керуючи автомобілем «Ауді А8», реєстраційний номер АЕ1234ВР, при зустрічному роз’їзді, не врахував дорожньої'
        'обстановки, не дотримався безпечного бокового інтервалу та скоїв зіткнення з автомобілем «Мерседес Бенц» С 600, реєстраційний номер АА0000МІ, під керуванням'
        'водія  Петренко О.О., який рухався в зустрічному напрямку прямо. Внаслідок даної ДТП транспортні засоби отримали механічні пошкодження, чим спричинено матеріальні збитки.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')
    
# --- КУпАП: ст. 122 ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('122' in message.text or 'ст. 122 ПДР' in message.text)
    and not any(
        x in message.text
        for x in [
            'знаків',
            'правил зупинки',
            'правил стоянки',
            'інвалідністю',
        ]
    )
)
def art122_category_select(message):
    bot.send_message(
        message.chat.id,
        '🚘 **ст. 122 КУпАП — Порушення ПДР**\nОберіть категорію правопорушення:',
        reply_markup=get_art122_menu(),
        parse_mode='Markdown',
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'Порушення вимог дорожніх знаків' in message.text
)
def art122_signs_info(message):
    text = (
        '🛑 **Порушення вимог дорожніх знаків (ст. 122 КУпАП)**\n\n'
        '11.04.2023р. о 12 год. 00 хв. в м. Рівне по вул. Соборна 10 водій керуючи'
        ' транспортним засобом ЗАЗ 969, НЗ АА0101АА, порушив вимогу дорожнього'
        ' знака:\n\n'
        '• **3.1 «Рух заборонено»**, а саме здійснив рух в зону дії знака, чим'
        ' порушив п.3.1, додатку 1, розділу 34 ПДР.\n'
        '• керуючи механічним транспортним засобом ЗАЗ 969, НЗ АА0101АА, порушив'
        ' вимогу дорожнього знаку **3.2 «Рух механічних транспортних засобів'
        ' заборонено»**, а саме здійснив рух в зону дії знака, чим порушив'
        ' п.3.2, додатку 1, розділу 34 ПДР.\n'
        '• **3.21 «В’їзд заборонено»**, а саме здійснив в’їзд в зону дії знака,'
        ' чим порушив п.3.21, додатку 1, розділу 34 ПДР.\n'
        '• **3.34 «Зупинку заборонено»**, а саме здійснив зупинку в зоні дії'
        ' знака, чим порушив п.3.34, додатку 1, розділу 34 ПДР.\n'
        '• **3.35 «Стоянку заборонено»**, а саме здійснив стоянку в зоні дії'
        ' знака, чим порушив п.3.35, додатку 1, розділу 34 ПДР.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'Порушення правил зупинки' in message.text
)
def art122_stopping_info(message):
    text = (
        '🅿️ **Порушення правил зупинки (ст. 122 КУпАП)**\n\n'
        '11.04.2023р. о 12 год. 00 хв. в м. Рівне по вул. Соборна 10 водій керуючи'
        ' транспортним засобом ЗАЗ 969, НЗ АА0101АА, порушив правила зупинки, а'
        ' саме здійснив зупинку:\n\n'
        '• **на пішохідному переході** (на відстані 8м. від пішохідного переходу),'
        ' чим порушив п.15.9г ПДР.\n'
        '• **на перехресті** (на відстані 8м. від края перехрещуваної проїзної'
        ' частини), чим порушив п.15.9ґ ПДР.\n'
        '• **на відстані 25м., від посадкового майданчику** для зупинки'
        ' маршрутних транспортних засобів, чим порушив п.15.9е ПДР.\n'
        '• **безпосередньо в місці** (на відстані 8м. від) виїзду з прилеглої'
        ' території, чим порушив п.15.9и ПДР.\n'
        '• **у другому ряді** (поруч з іншим транспортним засобом, який стоїть'
        ' біля краю проїзною частини (на узбіччі)), чим порушив п.15.4 ПДР.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'Порушення правил стоянки' in message.text
)
def art122_parking_info(message):
    text = (
        '🚘 **ПРИКЛАД ФАБУЛИ ЗА ч. 1 ст. 122 КУпАП (Порушення правил'
        ' стоянки)**\n\n'
        '11.04.2023р. о 12 год. 00 хв. в м. Рівне по вул. Соборна 10 водій керуючи'
        ' транспортним засобом ЗАЗ 969, НЗ АА0101АА, порушив правила стоянки, а'
        ' саме здійснив стоянку:\n'
        '• на тротуарі, де для руху пішоходів залишається менше 1.5 метри, чим'
        ' порушив п.15.10в ПДР.\n'
        '• на відстані 4 метри від контейнерів (контейнерних майданчиків) для'
        ' збирання побутових відходів, чим порушив п.15.10е ПДР.\n'
        '• на газонах, чим порушив п.15.10є ПДР.\n\n'
        '───────────────────\n\n'
        '11.04.2023р. о 12 год. 00 хв. в м. Рівне по вул. Соборна 10 водій керуючи'
        ' вантажним транспортним засобом ЗИЛ 130, НЗ АА0101АА, порушив правила'
        ' стоянки, а саме здійснив стоянку на тротуарі, чим порушив п.15.10б'
        ' ПДР.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'Зупинка/стоянка для осіб з інвалідністю' in message.text
)
def art122_disability_info(message):
    text = (
        '♿️ **Зупинка/стоянка на місцях для осіб з інвалідністю (ст. 122'
        ' КУпАП)**\n\n'
        '11.04.2023р. о 12 год. 00 хв. в м. Рівне по вул. Соборна 10 водій керуючи'
        ' транспортним засобом ЗАЗ 969, НЗ АА0101АА:\n\n'
        '• здійснив зупинку (стоянку) у місці, що позначено **дорожнім знаком'
        ' 5.42.1 (5.42.2) «Місце для стоянки» (5.43 «Зона стоянки») з табличкою'
        ' 7.17 «Особи з інвалідністю»**, не будучи при цьому особою, визначеною'
        ' ЗУ «Про основи соціальної захищеності інвалідів в Україні», а також не'
        ' перевозивши таких осіб, чим порушив п.15.1 та п.5.42.1 додатку 1,'
        ' р.33 ПДР.\n\n'
        '• здійснив зупинку (стоянку) у місці, що позначено **дорожньою розміткою'
        ' 1.35**, яка позначає місця для паркування транспорту осіб з'
        ' інвалідністю, не будучи при цьому особою, визначеною ЗУ «Про основи'
        ' соціальної захищеності інвалідів в Україні», а також не перевозивши'
        ' таких осіб, чим порушив п.15.1 та п.1.35 додатку 2, розділу 34 ПДР.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

# --- КУпАП: ст. 178 ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('178' in message.text or 'Алкоголь' in message.text)
    and not any(x in message.text for x in ['ч. 1', 'ч. 2', 'ч. 3'])
)
def art178_category_select(message):
    bot.send_message(
        message.chat.id,
        '🍻 **ст. 178 КУпАП — Розпивання алкоголю / Поява у п’яному вигляді**\n\n'
        'Оберіть частину статті для перегляду фабул:',
        reply_markup=get_art178_menu(),
        parse_mode='Markdown',
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'ч. 1' in message.text
    and '178' in message.text
)
def art178_part1_info(message):
    text = (
        '🍺 **ПРИКЛАДИ ФАБУЛ ЗА Ч. 1 ст. 178 КУпАП**\n\n'
        '📌 **1. Поява у п’яному вигляді:**\n'
        '21.11.2016 об 17.00 у м.Київ, Солом’янський р-н, по вул. Донецька 10, гр.'
        ' (ПІБ) біля (зупинки громадського транспорту, під’їзд житлового'
        ' будинку, громадському транспорті, дитячому майданчику, школа, лікарня,'
        ' аптека, магазин, на вулицях, у закритих спортивних спорудах, у скверах,'
        ' парках, та інше) перебував у п’яному вигляді (ішов та хитався, мав'
        ' неохайний зовнішній вигляд, брудний, мокрий одяг, безцільно пересувається'
        ' з місця на місце, нечітка мова, лежав на землі,) чим ображав людську'
        ' гідність та громадську мораль.\n\n'
        '───────────────────\n\n'
        '📌 **2. Розпивання:**\n'
        '21.11.2016 об 17.00 у м.Київ, Солом’янський р-н, по вул. Донецька 10, гр.'
        ' (ПІБ) біля (зупинки громадського транспорту, під’їзд житлового'
        ' будинку, громадському транспорті, дитячому майданчику, школа, лікарня,'
        ' аптека, магазин, на вулицях, у закритих спортивних спорудах, у скверах,'
        ' парках, та інше) розпивав пиво «Оболонь», ємкістю 0,5 л. (алкогольний'
        ' напій – горілка «Державна», слабоалкогольний напій – «Бірмікс»).'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'ч. 2' in message.text
    and '178' in message.text
)
def art178_part2_info(message):
    text = (
        '🍻 **ПРИКЛАДИ ФАБУЛ ЗА Ч. 2 ст. 178 КУпАП (Повторно протягом'
        ' року)**\n\n'
        '📌 **1. Поява у п’яному вигляді (повторність):**\n'
        '21.11.2016 об 17.00 у м.Київ, Солом’янський р-н, по вул. Донецька 10, гр.'
        ' (ПІБ) біля (зупинки громадського транспорту, під’їзд житлового'
        ' будинку, громадському транспорті, дитячому майданчику, школа, лікарня,'
        ' аптека, магазин, на вулицях, у закритих спортивних спорудах, у скверах,'
        ' парках, та інше) перебував у п’яному вигляді (ішов та хитався, мав'
        ' неохайний зовнішній вигляд, брудний, мокрий одяг, безцільно пересувається'
        ' з місця на місце, нечітка мова, лежав на землі,) чим ображав людську'
        ' гідність та громадську мораль, чим вчинив повторно порушення протягом'
        ' року.\n\n'
        '───────────────────\n\n'
        '📌 **2. Розпивання (повторність):**\n'
        '21.11.2016 об 17.00 у м.Київ, Солом’янський р-н, по вул. Донецька 10, гр.'
        ' (ПІБ) біля (зупинки громадського транспорту, під’їзд житлового'
        ' будинку, громадському транспорті, дитячому майданчику, школа, лікарня,'
        ' аптека, магазин, на вулицях, у закритих спортивних спорудах, у скверах,'
        ' парках, та інше) розпивав пиво «Оболонь», ємкістю 0,5 л. (алкогольний'
        ' напій – горілка «Державна», слабоалкогольний напій – «Бірмікс»), чим'
        ' вчинив повторно порушення протягом року.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'ч. 3' in message.text
    and '178' in message.text
)
def art178_part3_info(message):
    text = (
        '🍷 **ПРИКЛАДИ ФАБУЛ ЗА Ч. 3 ст. 178 КУпАП (Двічі піддавався стягненню'
        ' протягом року)**\n\n'
        '📌 **1. Поява у п’яному вигляді:**\n'
        '21.11.2016 об 17.00 у м.Київ, Солом’янський р-н, по вул. Донецька 10, гр.'
        ' (ПІБ) біля (зупинки громадського транспорту, під’їзд житлового'
        ' будинку, громадському транспорті, дитячому майданчику, школа, лікарня,'
        ' аптека, магазин, на вулицях, у закритих спортивних спорудах, у скверах,'
        ' парках, та інше) перебував у п’яному вигляді (ішов та хитався, мав'
        ' неохайний зовнішній вигляд, брудний, мокрий одяг, безцільно пересувається'
        ' з місця на місце, нечітка мова, лежав на землі,) чим ображав людську'
        ' гідність та громадську мораль, та двічі протягом року піддавався'
        ' адміністративному стягненню.\n\n'
        '───────────────────\n\n'
        '📌 **2. Розпивання:**\n'
        '21.11.2016 об 17.00 у м.Київ, Солом’янський р-н, по вул. Донецька 10, гр.'
        ' (ПІБ) біля (зупинки громадського транспорту, під’їзд житлового'
        ' будинку, громадському транспорті, дитячому майданчику, школа, лікарня,'
        ' аптека, магазин, на вулицях, у закритих спортивних спорудах, у скверах,'
        ' парках, та інше) розпивав пиво «Оболонь», ємкістю 0,5 л. (алкогольний'
        ' напій – горілка «Державна», слабоалкогольний напій – «Бірмікс»), та'
        ' двічі протягом року піддавався адміністративному стягненню.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

# --- КУпАП: ст. 175-1 ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('175-1' in message.text or 'Куріння' in message.text)
    and 'ч. 1' not in message.text
    and 'ч. 2' not in message.text
)
def smoking_category_select(message):
    bot.send_message(
        message.chat.id,
        'Оберіть частину ст. 175-1 КУпАП для перегляду фабули та нормативної'
        ' бази:',
        reply_markup=get_smoking_menu(),
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('ч. 1' in message.text or 'ч.1' in message.text or 'ч 1' in message.text)
    and '175-1' in message.text
)
def smoking_part1_info(message):
    text = (
        '🚬 **ч. 1 ст. 175-1 КУпАП — Куріння тютюнових виробів у заборонених'
        ' місцях**\n\n'
        '📜 **Закон України від 22.09.2005 № 2899-IV.**\n\n'
        '⚖️ **Приклад фабули:**\n'
        '21.11.2016 об 17.00 у м. Рівному по вул. Київській, гр. (ПІБ) біля'
        ' (зупинки громадського транспорту, під’їзд житлового будинку,'
        ' громадському транспорті, дитячому майданчику, школа, лікарня, аптека,'
        ' магазин та інше) курив тютюновий виріб - сигарети «Море», у місці де це'
        ' заборонено Законом від 22.09.2005 № 2899-IV.\n\n'
        '───────────────────\n\n'
        "🏛 **Громадське місце** - частина (частини) будь-якої будівлі, споруди, яка доступна або відкрита для населення вільно, чи за запрошенням, або за плату, постійно, періодично або час від часу, в том числі під'їзди, а також підземні переходи, стадіони.\n\n"
        '📌 **Стаття 13 Закону № 2899-IV:**\n'
        '1) у ліфтах і таксофонах;\n'
        '2) у приміщеннях та на території закладів охорони здоров’я;\n'
        '3) у приміщеннях та на території навчальних закладів;\n'
        '4) на дитячих майданчиках;\n'
        '5) у приміщеннях та на території спортивних і фізкультурно-оздоровчих'
        ' споруд та закладів фізичної культури і спорту;\n'
        '6) у під’їздах житлових будинків;\n'
        '7) у підземних переходах;\n'
        '8) у транспорті загального користування, що використовується для'
        ' перевезення пасажирів;\n'
        '9) у приміщеннях закладів ресторанного господарства;\n'
        '10) у приміщеннях об’єктів культурного призначення;\n'
        '11) у приміщеннях органів державної влади та органів місцевого'
        ' самоврядування, інших державних установ;\n'
        '12) на стаціонарно обладнаних зупинках маршрутних транспортних засобів.\n\n'
        '⛔️ **За забороняється, крім спеціально відведених для цього місць,'
        ' куріння тютюнових виробів:**\n'
        '1) у приміщеннях підприємств, установ та організацій усіх форм'
        ' власності;\n'
        '2) у приміщеннях готелів та аналогічних засобів розміщення громадян;\n'
        '3) у приміщеннях гуртожитків;\n'
        '4) в аеропортах та на вокзалах.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('ч. 2' in message.text or 'ч.2' in message.text or 'ч 2' in message.text)
    and '175-1' in message.text
)
def smoking_part2_info(message):
    text = (
        '🚭 **ч. 2 ст. 175-1 КУпАП — Повторне протягом року вчинення'
        ' правопорушення**\n\n'
        '⚖️ **Приклад фабули:**\n'
        '21.11.2016 об 17.00 у м. Рівному по вул. Київській, гр. (ПІБ) біля'
        ' (зупинки громадського транспорту, під’їзд житлового будинку,'
        ' громадському транспорті, дитячому майданчику, школа, лікарня, аптека,'
        ' магазин та інше) курив тютюновий виріб - сигарети «Море», у місці де це'
        ' заборонено Законом від 22.09.2005 № 2899-IV, чим повторно вчинив'
        ' правопорушення.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

# --- Алгоритми ---

@bot.message_handler(
    func=lambda message: bool(message.text) and 'Алгоритми' in message.text
)
def algorithms_category_select(message):
    bot.send_message(
        message.chat.id,
        'Оберіть потрібний алгоритм дій:',
        reply_markup=get_algorithms_menu(),
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'виявленні ВНП' in message.text
)
def explosives_algorithm_info(message):
    text = (
        "💣 <b>При виявленні ВНП потрібно діяти за наступним алгоритмом та обов'язково увімкнути БОДІКАМ:</b>\n\n"
        "1. <b>Власна безпека:</b>\n"
        "   • не наближатись;\n"
        "   • використовувати засоби індивідуального захисту (бронежилет, каска) та мати при собі аптечку;\n"
        "   • категорично заборонено торкатися та пересувати предмет.\n\n"
        "2. <b>Забезпечити охорону місця події:</b>\n"
        "   • огородити місце події;\n"
        "   • не допускати сторонніх осіб.\n\n"
        "3. <b>Негайне інформування:</b>\n"
        "   • повідомити керівника ЗЗСО;\n"
        "   • повідомити безпосереднього керівника;\n"
        "   • повідомити ЧЧ КУПОЛ;\n"
        "   • повідомити ЧЧ (ВП ХРУП);\n"
        "   • потрібно зробити реєстрацію на лінію 102.\n\n"
        "4. <b>Організація евакуації:</b>\n"
        "   • за вказівкою керівника ЗЗСО (якщо цього вимагає ситуація, за погодженням керівника ЗЗСО) провести організовану евакуацію учнів та персоналу;\n"
        "   • діяти згідно з розробленим та затвердженим планом евакуації та алгоритмом дій у разі нападу або ризику нападу.\n\n"
        "5. <b>Здійснювати охорону місця події до прибуття СОГ та вибухотехніків.</b>\n\n"
        "6. <b>Далі діяти за їх вказівкою до завершення події.</b>\n\n"
        "7. <b>Зафіксувати, хто працював на місці (старшого СОГ, представника ДСНС, екіпажа ПП та інші).</b>\n\n"
        "8. <b>Подача електронного рапорта в групу.</b>\n\n"
        "9. <b>В планшеті з додаванням фотографій, осіб, речей та дій.</b>\n\n"
        "10. <b>За потреби письмовий рапорт.</b>"
    )

    markup = types.InlineKeyboardMarkup()
    btn_report = types.InlineKeyboardButton("📋 Приклад рапорту", callback_data="vnp_report_example")
    markup.add(btn_report)

    bot.send_message(message.chat.id, text, parse_mode='HTML', reply_markup=markup)

# --- Callback обробник для прикладу рапорту ВНП ---

@bot.callback_query_handler(func=lambda call: call.data == "vnp_report_example")
def handle_vnp_report_example(call):
    bot.answer_callback_query(call.id)
    text = (
        "📋 <b>ПРИКЛАД РАПОРТУ (ВНП)</b>\n\n"
        "<b>СОБ 107</b>\n"
        "Вул. Академіка Барабашова, 38Б.\n\n"
        "04.05.2026 близько 09 год 45 хв до інспектора СОБ звернувся технічний працівник ЗЗСО, "
        "який повідомив, що помітив підозрілий предмет біля школи. Інспектором було здійснено "
        "додатковий обхід території та у клумбі навпроти входу до ЗЗСО було виявлено предмет "
        "за зовнішніми ознаками схожий на СВП. Про подію було проінформовано директора Харківського "
        "ліцею № 107 Єсауленко Світлану Володимирівну. Інспектором СОБ було огороджено місце події "
        "та вжито усіх необхідних заходів задля забезпечення безпеки усіх учасників освітнього процесу. "
        "Про виявлення предмету було повідомлено ЧЧ УПП в Х/о ДПП, ЧЧ ХРУП 1 та сповіщено на лінію 102.\n\n"
        "На місці працювали екіпаж КУПОЛ 1202, СОГ ХРУП 1 капітан поліції Лучкін В. В., ДСНС начальник "
        "ДПРЧ 18 підполковник ДСНС Завірюха, ВТС - старший інспектор ВЗВ УВТМ Лемішка О. А., СБУ.\n\n"
        "За результатами перевірки вибухонебезпечних предметів не виявлено. Об'єктом була батарейка 18650 "
        "з перемикачем.\n\n"
        "<b>ЄО 14051 ХРУП 1.</b>"
    )
    bot.send_message(call.message.chat.id, text, parse_mode="HTML")

# --- Нормативно-правова база ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and (
        'Постанови/Накази' in message.text
        or 'Постанови' in message.text
        or 'Накази' in message.text
    )
)
def docs_category_select(message):
    bot.send_message(
        message.chat.id,
        'Оберіть потрібну постанову, наказ, закон або кодекс:',
        reply_markup=get_docs_menu(),
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'купап' in message.text.lower()
)
def doc_kupap_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити КУпАП на Zakon.Rada',
            url='https://zakon.rada.gov.ua/laws/show/8073-10#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '⚖️ **Кодекс України про адміністративні правопорушення (КУпАП)**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'кримінальний кодекс' in message.text.lower()
)
def doc_kk_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити ККУ на Zakon.Rada',
            url='https://zakon.rada.gov.ua/laws/show/2341-14#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '⚖️ **Кримінальний кодекс України (ККУ)**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'сімейний кодекс' in message.text.lower()
)
def doc_family_code_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Сімейний кодекс на Zakon.Rada',
            url='https://zakon.rada.gov.ua/laws/show/2947-14#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '⚖️ **Сімейний кодекс України**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'національну поліцію' in message.text.lower()
)
def doc_police_law_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити ЗУ «Про Національну поліцію»',
            url='https://zakon.rada.gov.ua/laws/show/580-19#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '👮 **Закон України «Про Національну поліцію»**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and message.text == '🎓 ЗУ Про освіту'
)
def doc_education_law_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити ЗУ «Про освіту»',
            url='https://zakon.rada.gov.ua/laws/show/2145-19#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '🎓 **Закон України «Про освіту»**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'середню освіту' in message.text.lower()
)
def doc_sec_education_law_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити ЗУ «Про загальну середню освіту»',
            url='https://zakon.rada.gov.ua/laws/show/651-14#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '🏫 **Закон України «Про повну загальну середню освіту»**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and 'охорону дитинства' in message.text.lower()
)
def doc_child_protection_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити ЗУ «Про охорону дитинства»',
            url='https://zakon.rada.gov.ua/laws/show/2402-14#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '👶 **Закон України «Про охорону дитинства»**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and '684' in message.text
)
def doc_684_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Постанову № 684',
            url='https://zakon.rada.gov.ua/laws/show/684-2017-%D0%BF#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '🏛 **Постанова КМУ № 684**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and '1513' in message.text
)
def doc_1513_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Постанову № 1513',
            url='https://zakon.rada.gov.ua/laws/show/1513-2025-%D0%BF#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '🏛 **Постанова КМУ № 1513**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and '663' in message.text
)
def doc_663_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Наказ № 663',
            url='https://zakon.rada.gov.ua/laws/show/z1590-24#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '📋 **Наказ МВС України № 663**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and '1646' in message.text
)
def doc_1646_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Наказ № 1646',
            url='https://zakon.rada.gov.ua/laws/show/z0111-20#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '📋 **Наказ МОН України № 1646**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and '1245' in message.text
)
def doc_1245_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Постанову № 1245',
            url='https://zakon.rada.gov.ua/laws/show/1245-2024-%D0%BF#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '🏛 **Постанова КМУ № 1245**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and message.text == '🏛 Постанова № 70'
)
def doc_70_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Постанову № 70',
            url='https://zakon.rada.gov.ua/laws/show/70-2026-%D0%BF#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '🏛 **Постанова КМУ № 70**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('685' in message.text or '1013' in message.text)
)
def doc_685_1013_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Наказ № 685/1013',
            url='https://zakon.rada.gov.ua/laws/show/z1583-23#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '📋 **Спільний наказ № 685/1013**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and '1395' in message.text
)
def doc_1395_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Наказ № 1395',
            url='https://zakon.rada.gov.ua/laws/show/z1408-15#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '📋 **Наказ МВС України № 1395**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and '1376' in message.text
)
def doc_1376_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Наказ № 1376',
            url='https://zakon.rada.gov.ua/laws/show/z1496-15#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '📋 **Наказ МВС України № 1376**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and message.text == '📋 Наказ № 70'
)
def doc_70_order_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Наказ № 70',
            url='https://zakon.rada.gov.ua/laws/show/z0250-16#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '📋 **Наказ МВС України № 70**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and message.text == '📋 Наказ № 961'
)
def doc_961_order_info(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            '🔗 Відкрити Наказ № 961',
            url='https://zakon.rada.gov.ua/laws/show/z1078-26#Text',
        )
    )
    bot.send_message(
        message.chat.id,
        '📋 **Наказ МВС України № 961**',
        parse_mode='Markdown',
        reply_markup=markup,
    )

# --- КУпАП: ст. 173-2 (Домашнє насильство - фабули) ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('173-2' in message.text or 'Домашнє насильство' in message.text)
    and '🚨' not in message.text
)
def violence_category_select(message):
    bot.send_message(
        message.chat.id,
        'Оберіть потрібний розділ:',
        reply_markup=get_violence_menu(),
    )

@bot.message_handler(
    func=lambda message: bool(message.text)
    and ('дитини' in message.text.lower() or 'дитин' in message.text.lower())
    and '122' not in message.text
)
def child_violence_info(message):
    fabula_text_1 = (
        '⚖️ **ПРИКЛАД ФАБУЛИ ЗА Ч. 2 СТ. 173-2 КУпАП**\n'
        '*(постраждала особа — присутня дитина)*\n\n'
        '«01.01.2026 близько 20:00 в приміщенні ПРУ КЗ «Харківський ліцей #153»'
        ' який знаходився за адресою: м. Харків, просп. Аерокосмічний, буд.1, кв.'
        ' 1, ПІБ (кривдник) вчинив домашнє насильство психологічного характеру у'
        ' відношенні дружини, ПІБ (постраждала особа), у присутності дитини'
        ' (сина, дочки, племінника…) ПІБ, дата народження, чим була завдана'
        ' шкода ПСИХІЧНОМУ здоров’ю потерпілого».\n\n'
        'ℹ️ *Якщо при вчиненні домашнього насильства (адміністративного'
        ' характеру) відносно дорослої особи присутня дитина (від народження до 18'
        ' років) складаються окремі протоколи: постраждала доросла особа та'
        ' постраждала присутня дитина!*'
    )

    fabula_text_2 = (
        '⚖️ **ПРИКЛАД ФАБУЛИ ЗА СТ. 173-2 КУпАП**\n'
        '*(насильство відносно неповнолітньої/малолітньої дитини)*\n\n'
        '«01.01.2026 близько 20:00 в приміщенні ПРУ КЗ «Харківський ліцей #153»'
        ' який знаходиться за адресою: м. Харків, просп. Аерокосмічний, буд.1, ПІБ'
        ' (кривдник) вчинив домашнє насильство психологічного характеру у'
        ' відношенні малолітньої/неповнолітньої доньки/сина, ПІБ (постраждала'
        ' особа), дата народження, а саме: ображав, принижував, залякував, чим'
        ' була завдана шкода ПСИХІЧНОМУ здоров’ю потерпілої».'
    )

    bot.send_message(message.chat.id, fabula_text_1, parse_mode='Markdown')
    bot.send_message(message.chat.id, fabula_text_2, parse_mode='Markdown')

# --- ОНОВЛЕНИЙ РОЗДІЛ: ст. 184 КУпАП ---

@bot.message_handler(
    func=lambda message: bool(message.text)
    and '184' in message.text
    and 'років' not in message.text
)
def art_184_info(message):
    text = (
        '🚸 **ст. 184 КУпАП — Невиконання батьками або особами, що їх замінюють,'
        " обов'язків щодо виховання дітей**\n\n📌 **Ч. 1:** Ухилення батьків або"
        ' осіб, які їх замінюють, від виконання передбачених законодавством'
        ' обов’язків щодо забезпечення необхідних умов життя, навчання та'
        ' виховання неповнолітніх дітей.\n\n⚖️ **Приклад фабули за ч. 1 ст. 184'
        ' КУпАП:**\n26.10.2025 о 10 год. 00хв. за адресою місто Харків вул. Грубника, 24, в приміщенні КЗ "Харківський ліцей №153"  (ПІБ) 07.01.1979 р.н., ухилився від належного виконання батьківських обов\'язків передбачених ч.1 ст.150 "Сімейного Кодексу України " , внаслідок чого її малолітній син (ПІБ) 14.10.2015 р.н., палив тютюнові вироби а саме електронну сигарету не встановленого типу.\n\n───────────────────\n\n📌 **Ч. 3:** Вчинення'
        ' неповнолітніми віком від 14 до 16 років правопорушення, відповідальність'
        ' за яке передбачено цим Кодексом (крім ч. 3 або ч. 4 ст.'
        ' 173-4).\n\n⚖️ **Приклад фабули за ч. 3 ст. 184 КУпАП:**\nГромадянка'
        " (ПІБ) будучи матір'ю неповнолітнього (ПІБ) 2011 року народження, який не досяг 16-річного віку, 15.06.2026 вчинив домашнє насильство відносно своєї сестри, а саме умисні дії психологічного характеру: ображав словесно, погрожував вбити, чим завдав їй психологічних страждань, унаслідок чого завдано шкоди психічному здоров’ю (ПІБ) відповідальність за яке передбачена ст. 173-2 КУпАП, чим вчинила правопорушення, передбачене ч. 3 ст. 184 КУпАП."
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text)
    and '173' in message.text
    and '173-2' not in message.text
    and '173-4' not in message.text
    and '173-7' not in message.text
    and '178' not in message.text
)
def art_173_info(message):
    text = (
        '🤪 **ст. 173 КУпАП — Дрібне хуліганство**\n\nДрібне хуліганство, тобто'
        ' нецензурна лайка в громадських місцях, образливе чіпляння до громадян та'
        ' інші подібні дії, що порушують громадський порядок і спокій'
        ' громадян.\n\n⚖️ **Приклади фабул:**\n\n📌 **Варіант 1 (Нецензурна'
        ' лайка):**\n01.01.2015 о 20 год. 05 хв. гр. (ПІБ),'
        ' перебуваючи в стані алкогольного сп’яніння, у громадському місці біля'
        ' буд. № 76/1 по просп. Миру в Хмельницькому, висловлювався нецензурною'
        ' лайкою на адресу гр. (ПІБ) (або перехожих), чим порушував'
        ' громадський порядок і спокій громадян.\n\n📌 **Варіант 2 (Справляння'
        ' природних потреб):**\n10.09.2015 о 20 год. 05 хв. гр. (ПІБ)'
        ' в м. Хмельницькому по вул. Проскурівського підпілля, 15,'
        ' справляв природні потреби поблизу дверей офісу «Сонечко», чим своїми'
        ' діями порушував громадський порядок.'
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(
    func=lambda message: bool(message.text) and 'Про бота' in message.text
)
def about_bot_info(message):
    about_text = (
        'ℹ️ **Про робочий помічник СОБ**\n\nЦей бот розроблений для швидкого'
        ' доступу до необхідної нормативно-правової бази, фабул адміністративних'
        ' правопорушень та алгоритмів дій Інспектора Служби Освітньої'
        ' Безпеки.\n\n👨‍💻 **З питань роботи бота звертайтеся до куратора.**'
    )
    bot.send_message(message.chat.id, about_text, parse_mode='Markdown')

# --- Запуск ---

if __name__ == '__main__':
    threading.Thread(target=run_flask, daemon=True).start()
    print('Бот успішно запущений...')

    while True:
        try:
            bot.polling(none_stop=True, interval=0, timeout=20)
        except Exception as e:
            print(f'Помилка під час виконання: {e}')
            time.sleep(5)
