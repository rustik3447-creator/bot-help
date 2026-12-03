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
    markup.add('🚬 ст. 175-1', '🚷 Булінг')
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
    markup.add('Рух заднім ходом', 'червоний сигнал')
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

def get_algorithms_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    markup.add('🚨 Домашнє насильство')
    markup.add('💜 Сексуальне домагання')
    markup.add('💣 Алгоритм дій при виявленні ВНП')
    markup.add('💊 Дії у разі виявлення наркотичних речовин в учня')
    markup.add('🧑‍🎓 Дії у разі правопорушення особою від 16 до 18 років')
    markup.add('🎒 Дії у разі правопорушення особою від 14 до 16 років')
    markup.add('👶 Дії у разі правопорушення особою до 14 років')
    markup.add('🔪 Виявлення предмета схожого на зброю')
    markup.add('🔙 Головне меню')
    return markup

# --- Inline-клавіатури для розділу "Домашнє насильство" ---

def dv_main_inline():
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn_zzso = types.InlineKeyboardButton("🏫 В ЗЗСО", callback_data="dv_zzso")
    btn_home = types.InlineKeyboardButton("🏠 Вдома", callback_data="dv_home")
    markup.add(btn_zzso, btn_home)
    return markup

def back_to_dv_main_inline():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("⬅️ Назад до вибору локації", callback_data="dv_main"))
    return markup

# --- Inline-клавіатури для розділу "Булінг" ---

def bullying_main_inline():
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn_alg = types.InlineKeyboardButton("📌 Алгоритм реагування", callback_data="bull_alg")
    markup.add(btn_alg)
    return markup

def bullying_alg_inline():
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn_head = types.InlineKeyboardButton("🏛 Алгоритм керівника ЗЗСО", callback_data="bull_head")
    btn_actions = types.InlineKeyboardButton("📝 Подальші дії", callback_data="bull_actions")
    markup.add(btn_head, btn_actions)
    return markup

def bullying_actions_inline():
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn_under_16 = types.InlineKeyboardButton("👶 До 16 років", callback_data="bull_under_16")
    btn_16_18 = types.InlineKeyboardButton("🧑 16–18 років", callback_data="bull_16_18")
    btn_over_18 = types.InlineKeyboardButton("👨 Від 18 років", callback_data="bull_over_18")
    btn_back = types.InlineKeyboardButton("⬅️ Назад до Алгоритму", callback_data="bull_alg")
    markup.add(btn_under_16, btn_16_18, btn_over_18, btn_back)
    return markup

def back_to_bull_alg_inline():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("⬅️ Назад до Алгоритму", callback_data="bull_alg"))
    return markup

def back_to_bull_actions_inline():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("⬅️ Назад до категорій віку", callback_data="bull_actions"))
    return markup

# --- Inline-клавіатури для розділу "Сексуальне домагання" ---

def sex_harass_main_inline():
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn_16_18 = types.InlineKeyboardButton("🧒 16-18 років", callback_data="sh_16_18")
    btn_18_plus = types.InlineKeyboardButton("👨 18+ років", callback_data="sh_18_plus")
    btn_14_16 = types.InlineKeyboardButton("🎒 14-16 років", callback_data="sh_14_16")
    btn_under_14 = types.InlineKeyboardButton("👶 До 14 років", callback_data="sh_under_14")
    markup.add(btn_16_18, btn_18_plus, btn_14_16, btn_under_14)
    return markup

def back_to_sh_main_inline():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("⬅️ Назад до вибору віку", callback_data="sh_main"))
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

# --- РОЗДІЛ: ЗВІТИ ---

@bot.message_handler(
    func=lambda message: bool(message.text) and 'Звіти' in message.text
)
def handle_reports_section(message):
    bot.send_message(
        message.chat.id,
        '📋 **Розділ подачі звітів та графіків**\nОберіть потрібну категорію:',
        reply_markup=get_reports_menu(),
        parse_mode='Markdown'
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'Забезпечення' in message.text
)
def handle_supply_select(message):
    bot.send_message(
        message.chat.id,
       '📦 **(Форма "Забезпечення" заповнюється перед початком навчального року та оновлюється у випадку заміни, здачі отримання техніки (окрім Б/К).)Перехід до заповнення форми забезпечення:**',
        reply_markup=get_schedule_inline(),
        parse_mode='Markdown'
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'Графік роботи ЗЗСО' in message.text
)
def handle_schedule_select(message):
    bot.send_message(
        message.chat.id,
        '⏰ **(Форма "Графік роботи ЗЗСО" заповнюється на початку кожної навчальної чверті та оновлюється, у випадку зміни графіку роботи ЗЗСО.)Перехід до заповнення/перегляду графіка роботи ЗЗСО:**',
        reply_markup=get_schedule_inline(),
        parse_mode='Markdown'
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'Щоденний звіт' in message.text
)
def handle_daily_reports_select(message):
    bot.send_message(
        message.chat.id,
        '📅 **(Форма "Щоденний звіт" заповнюється інспектором щоденно до 16 години) Оберіть ваш навчальний заклад (ЗЗСО) для подачі щоденного звіту:**',
        reply_markup=get_daily_reports_inline(),
        parse_mode='Markdown'
    )

@bot.message_handler(
    func=lambda message: bool(message.text) and 'Щомісячний звіт' in message.text
)
def handle_monthly_reports_select(message):
    bot.send_message(
        message.chat.id,
        '📅 **(Форма "Для звіту ДПД" (щомісячний звіт) заповнюється щомісяця з 22 по 25 число.) Оберіть ваш навчальний заклад (ЗЗСО) для подачі щомісячного звіту:**',
        reply_markup=get_monthly_reports_inline(),
        parse_mode='Markdown'
    )

# --- ОБРОБНИК SOS ---

@bot.message_handler(
    func=lambda message: bool(message.text) and 'SOS' in message.text
)
def handle_sos_alert(message):
    user = message.from_user

    if user.id in CUSTOM_NAMES:
        sender_name = CUSTOM_NAMES[user.id]
    else:
        full_name = f'{user.first_name} {user.last_name or ""}'.strip()
        sender_name = full_name if full_name else 'Невідомий користувач'

    username_str = f'@{user.username}' if user.username else 'не вказано'

    sos_text = (
        '🚨 <b>УВАГА! СИГНАЛ ТРИВОГИ (SOS)!</b> 🚨\n\n'
        f'👤 <b>Відправник:</b> {sender_name}\n'
        f'🆔 <b>ID:</b> <code>{user.id}</code>\n'
        f'🔗 <b>Профіль:</b> {username_str}\n\n'
        '⚠️ <b>Потрібна термінова допомога або реагування!</b>'
    )

    successful_sends = 0
    failed_sends = 0

    for recipient_id in SOS_RECIPIENTS:
        try:
            bot.send_message(recipient_id, sos_text, parse_mode='HTML')
            successful_sends += 1
        except Exception as e:
            failed_sends += 1
            print(f'❌ Помилка надсилання для ID {recipient_id}: {e}')

    status_msg = (
        f'🚨 <b>Сигнал SOS успішно передано!</b>\n\n✅ Доставлено в приват:'
        f' {successful_sends}'
    )
    if failed_sends > 0:
        status_msg += (
            f'\n⚠️ Не доставлено: {failed_sends} (користувач має натиснути /start у'
            ' боті)'
        )

    bot.reply_to(message, status_msg, parse_mode='HTML')

# --- РОЗДІЛ: АЛГОРИТМ ДІЙ ПРИ ДОМАШНЬОМУ НАСИЛЬСТВІ ---

@bot.message_handler(func=lambda message: bool(message.text) and '🚨 Домашнє насильство' in message.text)
def handle_domestic_violence_algorithm(message):
    text = (
        "<b>🚨 АЛГОРИТМ ДІЙ ІНСПЕКТОРА СОБ У РАЗІ ВИЯВЛЕННЯ ДОМАШНЬОГО НАСИЛЬСТВА</b>\n\n"
        "Оберіть де саме відбувається / було виявлено правопорушення:"
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=dv_main_inline())

@bot.callback_query_handler(func=lambda call: call.data.startswith("dv_"))
def handle_dv_callbacks(call):
    bot.answer_callback_query(call.id)

    if call.data == "dv_main":
        text = (
            "<b>🚨 АЛГОРИТМ ДІЙ ІНСПЕКТОРА СОБ У РАЗІ ВИЯВЛЕННЯ ДОМАШНЬОГО НАСИЛЬСТВА</b>\n\n"
            "Оберіть де саме відбувається / було виявлено правопорушення:"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=dv_main_inline()
        )

    elif call.data == "dv_zzso":
        text = (
            "<b>🏫 Алгоритм дій інспектора СОБ у разі виявлення домашнього насильства в ЗЗСО</b>\n\n"
            "1. <b>ОБОВ'ЯЗКОВО ВМИКАЄМО БОДІ-КАМЕРУ</b>\n"
            "<b>Отримання інформації:</b>\n"
            "• Анонімно\n"
            "• Від учнів\n"
            "• Від батьків\n"
            "• Від вчителів\n"
            "• Від адміністрації школи\n"
            "• Особисто побачили\n"
            "• Через АІКОМ\n\n"
            "2. <b>Встановити учасників:</b>\n"
            "• Постраждала особа\n"
            "• Кривдник\n"
            "• Свідки (за наявності)\n\n"
            "3. <b>Форми домашнього насильства:</b>\n"
            "• Фізичне\n"
            "• Психологічне\n"
            "• Економічне\n"
            "• Сексуальне\n\n"
            "4. <b>Кваліфікуючі ознаки:</b>\n"
            "• Потерпіла особа належить до визначеного кола осіб (члени сім'ї)\n"
            "• Наслідки (фізичні або психологічні страждання, розлади здоров'я, втрата працездатності, погіршення якості життя потерпілої особи)\n\n"
            "5. <b>Повідомлення адміністрації школи та психолога</b>\n"
            "<b>Дії керівника ЗЗСО:</b>\n"
            "• Повідомити службу у справах дітей та соціальну службу\n"
            "• Забезпечити психологічну та соціально-педагогічну підтримку\n"
            "• Зберегти конфіденційність інформації\n\n"
            "6. <b>Повідомлення керівництва відділу СОБ</b>\n\n"
            "7. <b>Припинити правопорушення</b>\n\n"
            "8. <b>Запитати чи потрібна домедична/медична допомога:</b>\n"
            "• У разі необхідності надаємо домедичну допомогу чи викликаємо БШМД\n\n"
            "9. <b>Окремо спілкуємось з постраждалою особою та кривдником</b>\n\n"
            "10. <b>Проводимо опитування</b> (дитину опитуємо в присутності психолога)\n\n"
            "11. <b>Якщо підтверджується, подальші дії:</b>\n"
            "• Збирання доказів або будь-яких фактичних даних, які свідчать про вчинення правопорушення\n"
            "• Робимо реєстрацію на лінію 102\n"
            "• Складаємо матеріали згідно ст. 173-2 КУпАП\n"
            "• Пишемо електронний та письмовий рапорт\n\n"
            "<b>📎 ДО ПРОТОКОЛУ ДОДАЄТЬСЯ:</b>\n"
            "• Рапорт\n"
            "• Пояснення учасників події\n"
            "• ТЗП (якщо складався)\n"
            "• Відео з бодікамери\n"
            "• Копія паспорта\n"
            "• Інші фактичні дані"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=back_to_dv_main_inline()
        )

    elif call.data == "dv_home":
        text = (
            "<b>🏠 Алгоритм дій інспектора СОБ у разі виявлення домашнього насильства, якщо це відбувається вдома</b>\n\n"
            "1. <b>Отримання інформації:</b>\n"
            "• Анонімно\n"
            "• Від учнів\n"
            "• Від батьків\n"
            "• Від вчителів\n"
            "• Від адміністрації школи\n"
            "• Особисто побачили\n"
            "• Через АІКОМ\n\n"
            "2. <b>Встановити учасників:</b>\n"
            "• Постраждала особа\n"
            "• Кривдник\n"
            "• Свідки (за наявності)\n\n"
            "3. <b>Форми домашнього насильства:</b>\n"
            "• Фізичне\n"
            "• Психологічне\n"
            "• Економічне\n"
            "• Сексуальне\n\n"
            "4. <b>Кваліфікуючі ознаки:</b>\n"
            "• Потерпіла особа належить до визначеного кола осіб (члени сім'ї)\n"
            "• Наслідки (фізичні або психологічні страждання, розлади здоров'я, втрата працездатності, погіршення якості життя потерпілої особи)\n\n"
            "5. <b>Повідомлення адміністрації школи та психолога</b>\n"
            "<b>Дії керівника ЗЗСО:</b>\n"
            "• Повідомити службу у справах дітей та соціальну службу\n"
            "• Забезпечити психологічну та соціально-педагогічну підтримку\n"
            "• Зберегти конфіденційність інформації\n\n"
            "6. <b>Повідомлення керівництва відділу СОБ</b>\n\n"
            "7. <b>Забезпечення безпеки постраждалої особи</b>\n\n"
            "8. <b>В присутності психолога опитати дитину</b>\n\n"
            "9. <b>Реєстрація на лінію 102</b> (за необхідності викликаємо БШМД) та повідомляємо СЮП, які повинні прибути на місце події\n\n"
            "10. <b>Документування:</b>\n"
            "• Відбираємо пояснення від вчителів, психолога, соціального педагога\n"
            "• Записуємо дані екіпажу патрульної поліції, працівника ювенальної превенції та БШМД, які працювали на місці події\n\n"
            "11. <b>Пишемо письмовий та електронний рапорт.</b>"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=back_to_dv_main_inline()
        )

# --- РОЗДІЛ: СЕКСУАЛЬНЕ ДОМАГАННЯ ---

@bot.message_handler(func=lambda message: bool(message.text) and 'Сексуальне домагання' in message.text)
def handle_sex_harassment_section(message):
    text = (
        "<b>💜 РЕАГУВАННЯ НА ВИПАДКИ СЕКСУАЛЬНОГО ДОМАГАННЯ</b>\n\n"
        "📹 <b>УВІМКНУТИ БОДІКАМ</b>\n\n"
        "<b>Загальні кроки реагування:</b>\n"
        "1. Отримання інформації від учнів, вчителів тощо.\n"
        "2. Повідомити безпосереднє керівництво, адміністрацію ЗЗСО та батьків учасників події.\n"
        "3. Спільно з адміністрацією ЗЗСО провести опитування учасників події.\n"
        "4. Кваліфікувати правопорушення (встановити наявність відомостей кримінального чи адміністративного характеру).\n"
        "5. За наявності відомостей кримінального характеру повідомити чергового ВП та здійснити реєстрацію за лінією 102.\n"
        "6. У разі відсутності відомостей кримінального характеру:\n"
        "   <i>У всіх випадках намагатись знайти якомога більше доказів (свідків, відео з відеокамер).</i>\n\n"
        "<b>Оберіть вікову категорію правопорушника нижче:</b>"
    )
    bot.send_message(
        message.chat.id,
        text,
        parse_mode="HTML",
        reply_markup=sex_harass_main_inline()
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("sh_"))
def handle_sex_harassment_callbacks(call):
    bot.answer_callback_query(call.id)

    if call.data == "sh_main":
        text = (
            "<b>💜 РЕАГУВАННЯ НА ВИПАДКИ СЕКСУАЛЬНОГО ДОМАГАННЯ</b>\n\n"
            "📹 <b>УВІМКНУТИ БОДІКАМ</b>\n\n"
            "<b>Оберіть вікову категорію правопорушника нижче:</b>"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=sex_harass_main_inline()
        )

    elif call.data == "sh_16_18":
        text = (
            "<b>🧒 ВІК ПРАВОПОРУШНИКА: 16-18 РОКІВ</b>\n\n"
            "В присутності батьків відібрати від нього пояснення (а також пояснення від батьків) "
            "та на загальних підставах скласти адміністративний протокол за <b>ст. 173-7 КУпАП</b>.\n\n"
            "<b>📝 ФАБУЛА:</b>\n"
            "<i>«25.05.2025 о 10 год. 00 хв. за адресою м. Харків вул. Садова буд. 75 гр. _________ 10.01.1979 р.н., "
            "перебуваючи у приміщенні КЗ ХЛ 138 ХМР допустив дії сексуального характеру щодо гр. _________ 10.09.2010 р.н., "
            "які полягали у принизливих вербальних висловлюваннях та непристойних жестах сексуального характеру, що принижувало "
            "гідність та створювало образливу, принизливу і психологічно дискомфортну обстановку, чим порушив вимоги ст. 1 ЗУ "
            "''Про забезпечення рівних прав та можливостей жінок та чоловіків'' та ч.2 ст. 54 ЗУ ''Про освіту''.»</i>\n\n"
            "<b>📎 ДО ПРОТОКОЛУ ДОДАЄТЬСЯ:</b>\n"
            "• Рапорт поліцейського\n"
            "• Пояснення (свідків, учасників події, правопорушника, потерпілого)\n"
            "• Відео з бодікамери\n"
            "• Копія паспорта (правопорушника)\n"
            "• Інші фактичні дані, які можуть свідчити про вчинення правопорушення (відео, фото, інше...)"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=back_to_sh_main_inline()
        )

    elif call.data == "sh_18_plus":
        text = (
            "<b>👨 ВІК ПРАВОПОРУШНИКА: 18+ РОКІВ</b>\n\n"
            "Якщо правопорушнику 18+ років, відібрати пояснення та скласти протокол за <b>ст. 173-7 КУпАП</b>.\n\n"
            "<b>📝 ФАБУЛА:</b>\n"
            "<i>«25.05.2025 о 10 год. 00 хв. за адресою м. Харків вул. Садова буд. 75 гр. _________ 10.01.1979 р.н., "
            "перебуваючи у приміщенні КЗ ХЛ 138 ХМР допустив дії сексуального характеру щодо гр. _________ 10.09.2010 р.н., "
            "які полягали у принизливих вербальних висловлюваннях та непристойних жестах сексуального характеру, що принижувало "
            "гідність та створювало образливу, принизливу і психологічно дискомфортну обстановку, чим порушив вимоги ст. 1 ЗУ "
            "''Про забезпечення рівних прав та можливостей жінок та чоловіків'' та ч.2 ст. 54 ЗУ ''Про освіту''.»</i>\n\n"
            "<b>📎 ДО ПРОТОКОЛУ ДОДАЄТЬСЯ:</b>\n"
            "• Рапорт поліцейського\n"
            "• Пояснення (свідків, учасників події, правопорушника, потерпілого)\n"
            "• Відео з бодікамери\n"
            "• Копія паспорта (правопорушника)\n"
            "• Інші фактичні дані, які можуть свідчити про вчинення правопорушення (відео, фото, інше...)"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=back_to_sh_main_inline()
        )

    elif call.data == "sh_14_16":
        text = (
            "<b>🎒 ВІК ПРАВОПОРУШНИКА: 14-16 РОКІВ</b>\n\n"
            "Якщо правопорушнику від 14 до 16 років, в присутності батьків відібрати пояснення від дитини та батьків, "
            "зробити копію свідоцтва про народження дитини, зробити копію паспорта батьків. "
            "Скласти протокол за <b>ч. 3 ст. 184 КУпАП</b>.\n\n"
            "<b>📝 ФАБУЛА:</b>\n"
            "<i>«25.05.2025 о 10 год. 00 хв. за адресою м. Харків вул. Садова 15 гр. _________ р.н., ухилився "
            "від належного виконання батьківських обов'язків внаслідок чого його син _________ 17.07.2012 р.н., "
            "перебуваючи у приміщенні КЗ ХЛ 153 ХМР вчинив правопорушення передбачене ч. 1 ст. 173-7 КУпАП, а саме показував "
            "нецензурні жести та словесно схиляв до сексуальних дій у бік гр. _________ 10.10.2010 р.н., що принижувало "
            "гідність та створювало образливу, принизливу і психологічно дискомфортну обстановку. Чим порушив ч. 1 ст. 150 Сімейного кодексу України.»</i>\n\n"
            "<b>📎 ДО ПРОТОКОЛУ ДОДАЄТЬСЯ:</b>\n"
            "• Рапорт поліцейського\n"
            "• Пояснення (свідків, учасників події, правопорушника, потерпілого)\n"
            "• Відео з бодікамери\n"
            "• Копія свідоцтва про народження\n"
            "• Копія паспорта (одного з батьків, або інших законних представників)"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=back_to_sh_main_inline()
        )

    elif call.data == "sh_under_14":
        text = (
            "<b>👶 ВІК ПРАВОПОРУШНИКА: ДО 14 РОКІВ</b>\n\n"
            "Якщо правопорушник від 0 до 14 років, в присутності батьків відібрати пояснення від дитини, "
            "відібрати пояснення від батьків, зробити копію свідоцтва про народження дитини, копію паспорта батьків. "
            "Відносно матері (батька) правопорушника складається протокол за <b>ч. 1 ст. 184 КУпАП</b>.\n\n"
            "<b>📝 ФАБУЛА:</b>\n"
            "<i>«25.05.2025 о 10 год. 00 хв. за адресою м. Харків вул. Садова буд. 75 гр. _________ р.н., ухилився "
            "від належного виконання батьківських обов'язків, внаслідок чого його малолітній син _________ 26.10.2015 р.н., "
            "перебуваючи у приміщенні КЗ ХЛ 138 ХМР вчинив дії сексуального характеру щодо учня _________ 30.07.2015 р.н., "
            "які полягали у образливих рухах тіла та висловлюваннях сексуального характеру, що принижувало гідність та "
            "створювало образливу, принизливу і психологічно дискомфортну обстановку. Чим порушив ч. 1 ст. 150 Сімейного кодексу України.»</i>\n\n"
            "<b>📎 ДО ПРОТОКОЛУ ДОДАЄТЬСЯ:</b>\n"
            "• Рапорт поліцейського\n"
            "• Пояснення (свідків, учасників події, правопорушника, потерпілого)\n"
            "• Відео з бодікамери\n"
            "• Копія свідоцтва про народження\n"
            "• Копія паспорта (одного з батьків, або інших законних представників)"
        )
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text,
            parse_mode="HTML",
            reply_markup=back_to_sh_main_inline()
        )

# --- РОЗДІЛ: БУЛІНГ ---

@bot.message_handler(func=lambda message: bool(message.text) and 'Булінг' in message.text)
def handle_bullying_section(message):
    bot.send_message(
        message.chat.id,
        "<b>Розділ: Реагування на випадки булінгу</b>\n\nОберіть потрібний підрозділ:",
        parse_mode="HTML",
        reply_markup=bullying_main_inline()
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("bull_"))
def handle_bullying_callbacks(call):
    bot.answer_callback_query(call.id)

    if call.data == "bull_main":
        bot.edit_message_text
