import json

AUTOMATIONS = [
  {"slug":"landing-bot","title":"Лендинг под ключ","emoji":"🌐","desc":"Бот сам генерит готовый HTML лендинга по ссылке-референсу или текстовому описанию. Без вашего участия — за несколько минут.","tag":"⭐ Новинка","tag_class":"real","price":"$9–29/лендинг","tech":"AI-генерация • HTML5 • CSS3 • JavaScript • Telegram Bot","features":["Отправьте ссылку на референс ИЛИ текстовое описание", "Бот сам генерит готовый HTML за несколько минут", "Адаптивный дизайн (мобильные + десктоп)", "Форма обратной связи с отправкой в Telegram", "SEO-оптимизация (мета-теги, Open Graph)", "Никакого участия с вашей стороны — всё автоматом", "Хостинг и домен — отдельная услуга (опционально)"],"how":"Отправляете боту ссылку на понравившийся лендинг ИЛИ текстовое описание («нужен лендинг для доставки суши, минимализм, красный цвет») → AI анализирует референс → генерит структуру, тексты, дизайн и вёрстку → бот отдаёт вам готовый HTML-файл. Всего несколько минут. Нужен хостинг и домен? Помогу отдельно."},
  {"slug":"tattoo-preview","title":"AI Примерка тату","emoji":"🔮","desc":"Фото тела + эскиз тату → реалистичная примерка за секунды. Клиент видит результат до сеанса.","tag":"⭐ Новинка","tag_class":"real","price":"от $29/мес","tech":"GPT Image 2 • Python • Aiogram • Telegram Bot","features":["Принимает фото участка тела","Принимает эскиз татуировки (2 файла)","AI накладывает тату на тело реалистично","Учитывает изгибы кожи и освещение","Готово за несколько секунд","Разные варианты размера и поворота","Клиент видит результат до сеанса","Меньше отказов — больше записей"],"how":"Отправляете боту фото участка тела и эскиз тату → AI анализирует анатомию и освещение → накладывает тату с учётом изгибов кожи → получаете реалистичную примерку. Клиент сразу видит как будет выглядеть — больше уверенности, меньше сомнений."},
  {"slug":"photo-animation","title":"Оживление фото","emoji":"🎞️","desc":"Фото → короткое видео со звуком или без. Оживи снимки, добавь движение и музыку за минуту.","tag":"⭐ Новинка","tag_class":"real","price":"от $19/видео","tech":"Kling • Runway • ElevenLabs • FFmpeg","features":["Оживление статичных фото в видео", "Анимация лиц: улыбка, моргание, поворот головы", "Добавление фонового звука или музыки", "Озвучка видео голосом (ElevenLabs)", "Без звука — просто красивая анимация", "Длительность от 3 до 30 секунд", "Готово за 1-2 минуты", "Поддержка форматов: MP4, WebM, GIF"],"how":"Отправляете боту фото → выбираете стиль анимации (плавное движение, анимация лица, параллакс) → добавляете музыку или оставляете без звука → получаете готовое короткое видео. Идеально для аватарок, сторис, презентаций и постов в соцсетях."},
  {"slug":"ai-assistant","title":"AI-ассистент в Telegram","emoji":"🤖","desc":"Умный бот на базе любой модели: ChatGPT, Claude, Gemini. С контекстом диалога.","tag":"⭐ Новинка","tag_class":"real","price":"от $1 500","tech":"Python • Aiogram • OpenAI API • Claude API • Gemini API","features":["Поддержка ChatGPT, Claude, Gemini — на выбор", "Контекст диалога с настраиваемой памятью", "Системный промпт под ваш бизнес", "Голосовые сообщения (распознавание + ответ)", "История диалогов с поиском", "Ролевые сценарии (продавец, поддержка, консультант)"],"how":"Настраиваю нейросеть под ваш бизнес: продавец, техподдержка или консультант. Системный промпт обучает модель вашим правилам. Клиенты общаются с AI как с живым сотрудником."},
  {"slug":"knowledge-bot","title":"Бот по базе знаний","emoji":"🧠","desc":"Загрузите документы, FAQ, инструкции — бот отвечает клиентам и сотрудникам 24/7.","tag":"⭐ Новинка","tag_class":"real","price":"от $2 000","tech":"Python • Aiogram • RAG • PostgreSQL • OpenAI Embeddings","features":["Загрузка PDF, DOCX, TXT, веб-страниц", "RAG-поиск по документам с цитированием", "Самообучается при добавлении новых документов", "FAQ-режим: быстрые ответы на частые вопросы", "Личный кабинет администратора", "Экспорт истории запросов"],"how":"Загружаете базу знаний (инструкции, регламенты, FAQ) → бот индексирует документы → отвечает клиентам и сотрудникам со ссылками на источники. Онбординг новичков, техподдержка, внутренний поиск."},
  {"slug":"video-summary-bot","title":"Саммари видео встреч","emoji":"🎥","desc":"Запись встречи → краткое содержание + перевод на любой язык. Экономит часы.","tag":"⭐ Новинка","tag_class":"real","price":"от $1 800","tech":"Python • Aiogram • OpenAI Whisper • GPT-5.5 • FFmpeg","features":["Распознавание речи из видео (Whisper)", "Краткое содержание: тезисы, решения, action items", "Перевод на 29 языков", "Хронометраж с привязкой к таймкодам", "Поддержка Zoom, Google Meet, Teams записей", "Авто-отправка участникам встречи"],"how":"Загружаете запись встречи → Whisper распознаёт речь → GPT выделяет ключевые решения и задачи → получаете саммари с таймкодами. Можно перевести на любой язык. Экономия 30+ минут после каждой встречи."},
  {"slug":"ai-secretary","title":"AI-секретарь для бизнеса","emoji":"📞","desc":"Звонки и сообщения 24/7: бронирует, консультирует, принимает заказы.","tag":"Бизнес","tag_class":"solution","price":"$79–299/мес","tech":"GPT-5.5 • ElevenLabs TTS/STT • Twilio","features":["Приём звонков 24/7", "Голосовые ответы как живой человек", "Бронирование и запись в календарь", "Приём заказов и оплат", "40+ голосов на 29 языках", "Интеграция с CRM"],"how":"Клиент звонит → AI-секретарь отвечает, бронирует, принимает заказ. Голос неотличим от человеческого. 24/7 без выходных, больничных и зарплаты. Окупается за первый месяц."},
  {"slug":"ai-aggregator","title":"Агрегатор нейронок","emoji":"⚡","desc":"Один бот = генерация текста, картинок, видео, озвучки + умный ассистент. 74+ моделей.","tag":"⭐ Новинка","tag_class":"real","price":"от $2 500","tech":"GPT-5.5 • GPT Image 2 • Kling • Sora 2 • ElevenLabs • Suno","features":["Генерация текста (GPT, Claude, Gemini)", "Создание изображений в 10+ стилях", "Видео по текстовому описанию", "Озвучка текста 40+ голосов", "Генерация музыки без копирайта", "74+ нейросети в одном интерфейсе"],"how":"Всё в одном боте: нужен текст — GPT, картинка — DALL-E, видео — Kling, озвучка — ElevenLabs. Не надо 10 подписок и 10 приложений. Один интерфейс, одна цена."},
  {"slug":"cs2-event-bot","title":"CS2 Event Bot","emoji":"🎮","desc":"Автоматическое создание турниров и ивентов. Сбор команд, турнирная сетка, уведомления игрокам. Полный цикл от регистрации до результатов.","tag":"Игры","tag_class":"solution","price":"от $1 500","tech":"Python • Aiogram • PostgreSQL • Docker","features":["Авто-создание опросов за день до игры", "Скилл-балансировка команд (KD / Импакт / R2.0)", "Рейтинг 2.0 и Импакт-рейтинг игроков", "MVP/EVP по игровым дням", "Мотивация и советы по форме", "Выбор карт голосованием", "Напоминания за 2 часа до игры", "Полная статистика 74+ нейросетей"],"how":"Бот полностью автоматизирует организацию CS2-матчей: создаёт опросы за день до игры, собирает участников, балансирует команды по скиллу (4 режима), ведёт детальную статистику с рейтингом 2.0 и импакт-метриками. Всё что нужно капитану — нажать одну кнопку."},
  {"slug":"content-parser-bot","title":"Content Parser Bot","emoji":"📡","desc":"Мониторинг любого количества каналов, AI-фильтрация и редактирование постов, авто-публикация в свои каналы.","tag":"Контент","tag_class":"solution","price":"от $2 000","tech":"Python • Aiogram • OpenAI API • n8n • PostgreSQL","features":["Мониторинг любого количества каналов одновременно", "AI-фильтрация: только релевантный контент", "AI-редактирование постов (рерайт, форматирование)", "Авто-публикация в свои каналы", "Настройка ключевых слов и тем", "Чёрные списки и исключения", "Статистика охватов и переходов"],"how":"Подключаете любые каналы-источники → бот собирает посты → AI фильтрует по вашим темам и ключевым словам → редактирует (рерайтит, форматирует, добавляет эмодзи) → публикует в ваши каналы. Хоть 10 источников, хоть 100 — без разницы. Экономит часы ручной работы каждый день."},
  {"slug":"ai-creative-hub","title":"AI Creative Hub","emoji":"🤖","desc":"GPT-ассистент + генерация изображений + создание видео. Три AI-инструмента в одном боте.","tag":"Контент","tag_class":"solution","price":"от $2 500","tech":"GPT-5.5 • GPT Image 2 • Kling • Sora 2 • ElevenLabs","features":["ChatGPT с контекстом диалога", "Генерация изображений в 10+ стилях", "Создание видео по текстовому описанию", "Голосовой ввод и вывод", "74 нейросети в одном интерфейсе", "История и избранное"],"how":"Три AI-инструмента объединены в одного бота: пишешь текст — получаешь ответ, картинку или видео. Не нужно переключаться между сервисами. Всё в Telegram, всё в одном окне."},
  {"slug":"game-finder-bot","title":"Game Finder Bot","emoji":"🔍","desc":"Подбор тиммейтов по скиллу, роли и рейтингу. Алгоритм как в Tinder для геймеров.","tag":"Игры","tag_class":"solution","price":"от $1 800","tech":"Python • Aiogram • PostgreSQL • Redis • ELO Rating","features":["Подбор по скиллу (ELO/MMR)", "Фильтр по роли, региону, языку", "Свайп-интерфейс (Tinder для тиммейтов)", "Рейтинг надёжности игроков", "Чат и голосовая связь", "Турнирный режим"],"how":"Игрок заполняет профиль (игра, роль, ранг) → бот подбирает тиммейтов по скиллу и стилю игры → свайп вправо = лайк → мэтч → играете. Алгоритм учитывает победы, K/D и токсичность. Как Tinder, но для геймеров."},
  {"slug":"tournament-bot","title":"Tournament Bot","emoji":"🏟️","desc":"Авто-сетка, расписание, результаты и трансляции. Киберспортивные турниры на автопилоте.","tag":"Игры","tag_class":"solution","price":"от $2 500","tech":"Python • Aiogram • PostgreSQL • Redis • WebSocket","features":["Авто-генерация сетки (Single/Double/Swiss)", "Расписание матчей с уведомлениями", "Лайв-результаты и статистика", "Интеграция со стрим-платформами", "Призовой фонд и донаты", "Дисциплины: CS2, Dota 2, Valorant, LoL"],"how":"Создаёте турнир → бот генерит сетку → игроки получают расписание → результаты обновляются в реальном времени → финал транслируется. Полный цикл от регистрации до награждения."},
  {"slug":"auto-reels","title":"Авто-рилсы для Instagram/TikTok","emoji":"🎬","desc":"Фото → AI-сценарий → озвучка → анимированный аватар. Готовый рилс за 2 минуты без съёмок.","tag":"Контент","tag_class":"solution","price":"$19–49/мес","tech":"GPT-5.5 • ElevenLabs • Kling Avatar","features":["Генерация сценария по фото", "Озвучка 40+ голосов на 29 языках", "Анимированный AI-аватар", "Авто-субтитры", "Форматы 9:16 и 1:1", "Пакетная обработка до 10 рилсов"],"how":"Загружаете 3-5 фото → AI пишет сценарий и подбирает музыку → ElevenLabs озвучивает → Kling Avatar анимирует лицо. 2 минуты — и рилс готов к публикации. Без студии, без монтажёра, без съёмок."},
  {"slug":"ai-catalog","title":"AI-каталог товаров","emoji":"🛍","desc":"Фото на телефон → удаление фона → студийное фото на любом фоне. 50 фото за час.","tag":"E-com","tag_class":"solution","price":"$29–99/мес","tech":"GPT Image 2 • Recraft • Topaz Upscale","features":["Удаление фона за секунды", "Замена фона: белый, студийный, лайфстайл", "Апскейл до 4K", "Пакетная обработка до 50 фото", "Генерация описаний товаров", "Авто-каталог с поиском"],"how":"Фоткаете товар на телефон в любых условиях → бот удаляет фон, ставит на студийный фон, апскейлит до 4K и генерирует описание. 50 товаров за час вместо дня работы студии. Экономия $200+ на фотосессии."},
  {"slug":"ai-music","title":"Генератор музыки","emoji":"🎵","desc":"Описание настроения → уникальный трек без копирайта. Для рилсов, подкастов, рекламы.","tag":"Контент","tag_class":"solution","price":"$9–29/мес","tech":"Suno API • FFmpeg","features":["Генерация по текстовому описанию", "10+ жанров и стилей", "Длительность от 30 сек до 4 мин", "Без копирайта — твой навсегда", "Скачивание в MP3/WAV", "API для интеграции"],"how":"Пишешь «энергичный трек для рилса в стиле phonk» → Suno генерирует 2-4 варианта. Выбираешь лучший, скачиваешь — и он твой. Никаких роялти и блокировок."},
  {"slug":"ai-teacher","title":"AI-учитель / Корпоративное обучение","emoji":"🎓","desc":"Скрипт урока → видео-лекция с виртуальным преподавателем. 30 языков.","tag":"EdTech","tag_class":"solution","price":"$99–499/курс","tech":"Kling Avatar • ElevenLabs • GPT-5.5","features":["Виртуальный преподаватель-аватар", "30 языков озвучки", "Интерактивные тесты после урока", "Сертификаты о прохождении", "Геймификация и прогресс", "LMS-интеграция"],"how":"Загружаете учебный материал → GPT структурирует в уроки → Kling Avatar читает лекцию → ElevenLabs озвучивает. Курс из 20 уроков готов за день вместо месяца работы методиста."},
  {"slug":"ai-photo","title":"Профессиональное фото из селфи","emoji":"📸","desc":"5 селфи → 50 фото в разных стилях. Замена фотосессии за $200+.","tag":"Контент","tag_class":"solution","price":"$14–39/пакет","tech":"GPT Image 2 • Topaz Upscale","features":["50 фото из 5 селфи", "10+ стилей (деловой, casual, студия)", "Апскейл до 4K", "Разные фоны и освещение", "Идеально для LinkedIn, Tinder", "Готово за 10 минут"],"how":"Отправляешь 5 селфи → AI анализирует лицо → генерирует 50 фото в выбранных стилях. Костюм, студийный свет, другой фон — всё без фотостудии. Замена фотосессии за $200+."},
  {"slug":"ai-digest","title":"AI-дайджест новостей в видео","emoji":"📰","desc":"Подписка на темы → каждое утро видео-дайджест с ведущим-аватаром.","tag":"Контент","tag_class":"solution","price":"$9–19/мес","tech":"GPT-5.5 • ElevenLabs • Sora 2","features":["Персонализированные темы", "Видео-ведущий аватар", "Ежедневный выпуск 5-10 мин", "Подписка на источники", "Авто-монтаж и субтитры", "Архив выпусков"],"how":"Выбираешь темы и источники → каждое утро в 8:00 получаешь готовый видео-дайджест. Аватар-ведущий озвучивает главные новости за 5 минут. Вместо часа чтения ленты."},
  {"slug":"ai-interior","title":"AI-дизайнер интерьера","emoji":"🏠","desc":"Фото комнаты → 10 стилей за секунды. Клиент видит результат сразу.","tag":"Бизнес","tag_class":"solution","price":"$19–49/проект","tech":"GPT Image 2 • GPT-5.5","features":["10+ стилей интерьера", "Загрузка фото и плана комнаты", "Реалистичная визуализация", "Генерация сметы материалов", "Мебель из реальных магазинов", "Экспорт в PDF для клиента"],"how":"Фоткаешь комнату → AI генерирует 10 вариантов дизайна в разных стилях. Клиент выбирает → получает смету и список мебели. Дизайн-проект за час вместо недели."},
  {"slug":"ai-moderation","title":"AI-модератор UGC-контента","emoji":"🛡","desc":"Проверка фото и текста: мат, нагота, спам. 10K проверок мгновенно.","tag":"Безопасность","tag_class":"solution","price":"$49–199/мес","tech":"GPT-5.5 • Gemini 3 Pro • Clarifai","features":["Проверка фото и видео", "Детект мата и токсичности", "Поиск чужих брендов и лого", "Анти-спам фильтр", "10K+ проверок в минуту", "Кастомные правила модерации"],"how":"Пользователь загружает фото → AI проверяет: мат, нагота, чужие бренды, спам. 10 000 проверок в минуту. Ручной модератор проверяет 100 в час. Разница — 6000x."},
  {"slug":"ai-dubbing","title":"Переозвучка видео на 10 языков","emoji":"🎤","desc":"Видео → распознавание → перевод → озвучка тем же голосом. Один ролик на 10 языков за час.","tag":"Контент","tag_class":"solution","price":"$29–99/видео","tech":"ElevenLabs STT • GPT-5.5 • ElevenLabs TTS","features":["Распознавание речи (STT)", "Перевод на 29 языков", "Озвучка с сохранением голоса", "Авто-субтитры", "Липсинк под новый язык", "Пакетная обработка"],"how":"Загружаешь видео → AI распознаёт речь → переводит на 10 языков → озвучивает ТЕМ ЖЕ голосом с липсинком. Один ролик → 10 рынков за час. Без студии дубляжа."},
  {"slug":"shop-bot","title":"ShopBot — магазин в Telegram","emoji":"🛒","desc":"Каталог товаров, корзина и оплата прямо в мессенджере. Приём заказов 24/7.","tag":"E-commerce","tag_class":"solution","price":"от $1 500","tech":"Python • Aiogram • Stripe/YooKassa • PostgreSQL","features":["Каталог с категориями", "Корзина и оформление", "Оплата картой / crypto", "Уведомления о статусе", "Админ-панель", "Интеграция с CRM"],"how":"Полноценный магазин внутри Telegram: клиент листает каталог как в приложении, добавляет в корзину, оплачивает картой. Вы получаете заказ в CRM. Никакого сайта, никаких маркетплейсов."},
  {"slug":"booking-bot","title":"Smart Booking — онлайн-запись","emoji":"📋","desc":"Запись клиентов, напоминания, база с историей. Для салонов, клиник, фитнеса.","tag":"Services","tag_class":"solution","price":"от $1 200","tech":"Python • Aiogram • Google Calendar • PostgreSQL","features":["Календарь с слотами", "Авто-напоминания за 24ч/1ч", "История записей клиента", "Онлайн-оплата", "Отмены и переносы", "Админ-панель"],"how":"Клиент выбирает услугу и время → бот бронирует, шлёт напоминания, принимает оплату. Администратор видит загрузку в реальном времени. Меньше неявок, больше записей."},
  {"slug":"checkout-bot","title":"Чекаут-бот","emoji":"💳","desc":"Оформление заказа в 1 клик, апсейл, возврат брошенных корзин. Рост конверсии +30%.","tag":"E-commerce","tag_class":"solution","price":"от $1 500","tech":"Python • Aiogram • Stripe/YooKassa • PostgreSQL","features":["Оформление в 1 клик", "Умный апсейл и кросс-сейл", "Возврат брошенных корзин", "Оплата картой / crypto / СБП", "Чеки в Telegram", "Интеграция с CRM"],"how":"Клиент добавляет товар → бот предлагает дополнения (апсейл) → оформление в 1 клик. Бросил корзину? Бот напомнит через час и предложит скидку. +30% к конверсии."},
  {"slug":"feedback-bot","title":"Feedback-бот","emoji":"⭐","desc":"Авто-сбор отзывов после покупки, генерация видео-отзывов, публикация в соцсетях.","tag":"E-commerce","tag_class":"solution","price":"от $1 200","tech":"Python • Aiogram • GPT-5.5 • ElevenLabs • PostgreSQL","features":["Авто-сбор отзывов после покупки", "Генерация видео-отзывов с AI-аватаром", "Публикация в соцсети и на сайт", "Рейтинг товаров и продавцов", "Ответы на негативные отзывы", "Программа лояльности за отзывы"],"how":"После покупки бот просит отзыв → клиент пишет текст или записывает голос → AI генерирует видео-отзыв с аватаром → публикуется на сайте и в соцсетях. +50% отзывов за месяц."},
  {"slug":"lms-bot","title":"LMS Bot — онлайн-школа","emoji":"🎓","desc":"Уроки, тесты, домашки, оплата и сертификаты. Полноценная LMS без платформы.","tag":"EdTech","tag_class":"solution","price":"от $3 000","tech":"Python • Aiogram • PostgreSQL • Stripe","features":["Уроки с медиа-контентом", "Тесты и домашки", "Оплата курсов", "Сертификаты", "Геймификация", "Прогресс-трекинг"],"how":"Загружаете уроки → бот ведёт студента по курсу: теория, тесты, домашки с проверкой. После курса — сертификат. Геймификация удерживает вовлечённость. Всё в Telegram."},
  {"slug":"delivery-bot","title":"Delivery Bot — доставка","emoji":"🚕","desc":"Приём заказов, трекинг курьера, Push-уведомления клиенту.","tag":"Logistics","tag_class":"solution","price":"от $2 000","tech":"Python • Aiogram • Google Maps API • PostgreSQL","features":["Приём заказов", "Трекинг курьера на карте", "Push-уведомления", "Фотоотчёты", "Маршрутные листы", "Чат с клиентом"],"how":"Клиент заказывает → бот назначает курьера → трекинг в реальном времени → фотоотчёт о доставке. Клиент видит где заказ. Вы видите эффективность курьеров."},
  {"slug":"trader-bot","title":"Trader Bot — трейдинг","emoji":"💰","desc":"Сигналы, алерты по уровням, P&L в реальном времени. Интеграция с биржами.","tag":"FinTech","tag_class":"solution","price":"от $2 500","tech":"Python • CCXT • Binance API • PostgreSQL • Redis","features":["Торговые сигналы", "Алерты по уровням", "P&L в реальном времени", "Интеграция с 10+ биржами", "Риск-менеджмент", "Уведомления 24/7"],"how":"Бот подключается к Binance/Bybit через API → отслеживает уровни, шлёт сигналы, показывает прибыль/убыток. Портфель и сделки без терминала. Трейдинг из Telegram."},
  {"slug":"clinic-bot","title":"Clinic Bot — медицина","emoji":"🏥","desc":"Запись к врачу, напоминания, онлайн-консультации. Под защитой.","tag":"HealthTech","tag_class":"solution","price":"от $3 000","tech":"Python • Aiogram • PostgreSQL • AES-256","features":["Запись к врачу", "Напоминания за 24ч/1ч", "Онлайн-консультации", "Карточка пациента", "История приёмов", "Шифрование данных"],"how":"Пациент записывается → бот шлёт напоминания, хранит карточку и историю. Данные зашифрованы (AES-256). Меньше неявок, всё под защитой. Врач видит расписание в реальном времени."},
  {"slug":"event-bot","title":"Event Ticket Bot — ивенты","emoji":"🎫","desc":"Продажа билетов, QR-коды на входе, рассадка залов.","tag":"Events","tag_class":"solution","price":"от $1 800","tech":"Python • Aiogram • QR-коды • PostgreSQL","features":["Продажа билетов", "QR-коды на входе", "Рассадка залов", "Личный кабинет гостя", "Управление залом", "Оплата картой"],"how":"Гость покупает билет → получает QR-код → на входе сканируют. Админ видит заполненность зала и продажи в реальном времени. Для концертов, конференций, вечеринок."},
  {"slug":"restaurant-bot","title":"Restaurant Bot — общепит","emoji":"🍽️","desc":"Электронное меню с фото, предзаказ, бронь столиков.","tag":"HoReCa","tag_class":"solution","price":"от $1 500","tech":"Python • Aiogram • PostgreSQL • Stripe","features":["Меню с фото", "Предзаказ к времени", "Бронь столиков", "Оплата счёта", "Программа лояльности", "Отзывы и рейтинг"],"how":"Гость сканирует QR на столе → меню с фото → заказ → оплата. Бронь столиков онлайн. Бонусы за частые визиты. Меньше официантов, быстрее обслуживание."},
  {"slug":"quiz-bot","title":"Quiz Bot — викторины","emoji":"🎯","desc":"Викторины, опросы, квизы с геймификацией для команд. Вовлечённость +300%.","tag":"EdTech","tag_class":"solution","price":"от $1 000","tech":"Python • Aiogram • PostgreSQL • Redis","features":["Конструктор викторин и опросов", "Таймер и рейтинг в реальном времени", "Командный и личный зачёт", "Геймификация: ачивки и бейджи", "Экспорт результатов в Excel", "Шаблоны: квиз, опрос, тест, турнир"],"how":"Создаёте викторину в админке → участники подключаются по ссылке → вопросы с таймером → рейтинг обновляется после каждого раунда → победители получают ачивки. Идеально для тимбилдинга и обучения."},
  {"slug":"mentor-bot","title":"Mentor Bot — наставник","emoji":"🌱","desc":"AI-наставник с персональным планом развития и трекингом прогресса сотрудника.","tag":"HR Tech","tag_class":"solution","price":"от $2 000","tech":"Python • Aiogram • GPT-5.5 • PostgreSQL","features":["Персональный план развития", "Еженедельные чекины и ревью", "AI-рекомендации по навыкам", "Трекинг прогресса и KPI", "Библиотека материалов", "Интеграция с HR-системами"],"how":"Сотрудник проходит онбординг-оценку → AI строит план развития → еженедельные чекины с вопросами → бот отслеживает прогресс и даёт рекомендации. Адаптация новичков за 2 недели вместо 2 месяцев."},
  {"slug":"realestate-bot","title":"Real Estate Bot — недвижимость","emoji":"🏠","desc":"Каталог объектов с фильтрами, заявки на просмотр, ипотечный калькулятор.","tag":"Real Estate","tag_class":"solution","price":"от $2 000","tech":"Python • Aiogram • PostgreSQL • CRM API","features":["Каталог с фильтрами", "Заявки на просмотр", "Ипотечный калькулятор", "Интеграция с CRM", "Уведомления о новых ЖК", "Авто-подбор похожих"],"how":"Клиент фильтрует объекты → выбирает → заявка на просмотр → лид в CRM застройщика. Ипотечный калькулятор сразу. Весь путь клиента в одном боте."},
  {"slug":"hr-bot","title":"HR Bot — рекрутинг","emoji":"💼","desc":"Сбор резюме, автоматические тесты, онбординг новичков.","tag":"HR Tech","tag_class":"solution","price":"от $1 800","tech":"Python • Aiogram • PostgreSQL • Google Sheets","features":["Сбор и парсинг резюме", "Авто-тесты кандидатов", "Онбординг новичков", "Пайплайн кандидатов", "Уведомления HR", "Интеграция с HH.ru"],"how":"Кандидат откликается → бот собирает резюме, задаёт скрининг-вопросы, отправляет тесты. HR видит пайплайн. Онбординг новичка автоматизирован. Найм без рутины."}
]

CSS_TEMPLATE = '''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — SmartBot</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<meta property="og:title" content="{title} — SmartBot">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="SmartBot">
<meta property="og:locale" content="ru_RU">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title} — SmartBot">
<meta name="twitter:description" content="{desc}">
<link rel="canonical" href="https://smartbot.by/automations/{slug}.html">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
  :root{{
    --bg:#07070e;--bg-card:#0e0e1a;--bg-card2:#121223;
    --border:#1e1e38;--border-light:#2a2a48;
    --text:#e2e4f0;--text-dim:#7b7d9a;
    --accent:#4f6ef6;--accent2:#8b5cf6;--accent3:#06b6d4;
    --green:#10b981;--green2:#34d399;
    --radius:16px;--radius-sm:10px;--radius-lg:24px;
  }}
  body{{
    font-family:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;
    background:var(--bg);color:var(--text);line-height:1.6;
    -webkit-font-smoothing:antialiased;min-height:100vh;
  }}
  .container{{max-width:900px;margin:0 auto;padding:0 24px}}
  
  /* Back */
  .back{{display:inline-flex;align-items:center;gap:6px;color:var(--text-dim);text-decoration:none;font-size:.88rem;margin:32px 0 0;transition:color .2s}}
  .back:hover{{color:var(--text)}}
  
  /* Hero */
  .detail-hero{{padding:60px 0 40px;text-align:center;border-bottom:1px solid var(--border);margin-bottom:48px}}
  .detail-emoji{{font-size:4rem;margin-bottom:16px}}
  .detail-hero h1{{font-size:clamp(1.8rem,4vw,2.8rem);margin-bottom:12px;letter-spacing:-.015em}}
  .detail-hero .subtitle{{color:var(--text-dim);font-size:1.1rem;max-width:600px;margin:0 auto 24px;line-height:1.65}}
  .detail-tags{{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}}
  .detail-tag{{
    padding:6px 14px;border-radius:100px;font-size:.8rem;font-weight:600;
    background:rgba(79,110,246,.1);color:#7b9cf6;border:1px solid rgba(79,110,246,.15);
  }}
  .detail-tag.price{{background:rgba(16,185,129,.1);color:var(--green2);border-color:rgba(16,185,129,.2)}}
  .detail-tag.real{{background:rgba(16,185,129,.12);color:var(--green2);border-color:rgba(16,185,129,.2)}}
  
  /* Sections */
  .section{{margin-bottom:48px}}
  .section h2{{font-size:1.5rem;margin-bottom:16px;letter-spacing:-.01em}}
  .section h2 span{{background:linear-gradient(135deg,#60a5fa,#c084fc);-webkit-background-clip:text;-webkit-text-fill-color:transparent}}
  
  /* Features */
  .features{{list-style:none;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}}
  @media(max-width:600px){{.features{{grid-template-columns:1fr}}}}
  .features li{{
    padding:14px 18px;background:var(--bg-card);border:1px solid var(--border);
    border-radius:var(--radius-sm);font-size:.92rem;display:flex;align-items:center;gap:10px;
  }}
  .features li::before{{content:'✓';color:var(--green);font-weight:700;flex-shrink:0}}
  
  /* How */
  .how-box{{
    background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);
    padding:28px;font-size:.95rem;line-height:1.7;color:var(--text-dim);
    position:relative;overflow:hidden;
  }}
  .how-box::before{{
    content:'';position:absolute;top:-40px;right:-40px;width:120px;height:120px;
    background:radial-gradient(circle,rgba(79,110,246,.08),transparent 70%);
    pointer-events:none;
  }}
  
  /* CTA */
  .cta-box{{
    text-align:center;padding:48px 24px;margin:48px 0 64px;
    background:linear-gradient(135deg,rgba(79,110,246,.06),rgba(139,92,246,.06));
    border:1px solid rgba(79,110,246,.18);border-radius:var(--radius-lg);
  }}
  .cta-box h2{{font-size:1.5rem;margin-bottom:8px}}
  .cta-box p{{color:var(--text-dim);margin-bottom:24px}}
  .btn{{
    display:inline-flex;align-items:center;gap:8px;padding:14px 32px;
    border-radius:var(--radius-sm);font-weight:600;font-size:.95rem;
    text-decoration:none;cursor:pointer;border:none;font-family:inherit;
    background:linear-gradient(135deg,var(--accent),#6366f1);
    color:#fff;box-shadow:0 0 30px rgba(79,110,246,.25);
    transition:all .3s;
  }}
  .btn:hover{{transform:translateY(-2px);box-shadow:0 8px 40px rgba(79,110,246,.4)}}
  
  /* Form */
  .detail-form{{display:flex;flex-direction:column;gap:12px;max-width:400px;margin:0 auto}}
  .detail-form input,.detail-form textarea{{
    width:100%;padding:13px 16px;border-radius:var(--radius-sm);
    background:var(--bg);border:1px solid var(--border);
    color:var(--text);font-family:inherit;font-size:.92rem;outline:none;
    transition:border-color .3s
  }}
  .detail-form input:focus,.detail-form textarea:focus{{border-color:var(--accent)}}
  .detail-form textarea{{resize:vertical;min-height:80px}}
  .detail-form .btn{{width:100%;justify-content:center}}
  .detail-success{{display:none;text-align:center;padding:20px;animation:successIn .5s cubic-bezier(.33,1,.68,1)}}
  .detail-success h3{{font-size:1.2rem;margin-bottom:6px}}
  .detail-success p{{color:var(--text-dim);font-size:.9rem}}
  @keyframes successIn{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}

</style>
</head>
<body>
<div class="container">
  <a href="/" class="back">← Назад к проектам</a>
  <div class="detail-hero">
    <div class="detail-emoji">{emoji}</div>
    <h1>{title}</h1>
    <p class="subtitle">{desc}</p>
    <div class="detail-tags">
      <span class="detail-tag {tag_class}">{tag}</span>
      <span class="detail-tag">{tech}</span>
    </div>
  </div>
  
  <div class="section">
    <h2><span>Возможности</span></h2>
    <ul class="features">
      {features_html}
    </ul>
  </div>
  
  <div class="section">
    <h2><span>Как это работает</span></h2>
    <div class="how-box">{how}</div>
  </div>
  
  <div class="cta-box">
    <h2>Заинтересовало?</h2>
    <p>Оставьте заявку — обсудим задачу и подберём решение</p>
    <form class="detail-form" id="detailForm" onsubmit="submitDetailForm(event)">
      <input type="text" name="name" placeholder="Ваше имя" required>
      <input type="text" name="contact" placeholder="Telegram или телефон" required>
      <textarea name="message" placeholder="Что нужно сделать? (необязательно)" rows="3"></textarea>
      <button type="submit" class="btn">🚀 Отправить заявку</button>
    </form>
    <div class="detail-success" id="detailSuccess">
      <h3>✅ Заявка отправлена!</h3>
      <p>Свяжемся с вами в течение часа.</p>
    </div>
  </div>
</div>
<script>
async function submitDetailForm(e){{
  e.preventDefault();
  var f=document.getElementById('detailForm');
  var btn=f.querySelector('button');
  btn.textContent='Отправка...';btn.disabled=true;
  try{{
    var r=await fetch('/api/contact',{{
      method:'POST',
      headers:{{'Content-Type':'application/json'}},
      body:JSON.stringify({{
        name:f.name.value.trim(),
        contact:f.contact.value.trim(),
        message:f.message.value.trim(),
        project:document.title.replace(' — BotForge','')
      }})
    }});
    if(r.ok){{f.style.display='none';document.getElementById('detailSuccess').style.display='block'}}
    else{{alert('Ошибка отправки. Попробуйте ещё раз.')}}
  }}catch(e){{alert('Ошибка сети. Попробуйте позже.')}}
  btn.textContent='🚀 Отправить заявку';btn.disabled=false;
}}
</script>
<style>
.detail-form .field-wrap{position:relative;display:block;width:100%}
.detail-form .field-error{color:#ef4444;font-size:.8rem;margin:6px 0 0;display:none;text-align:left}
.detail-form .field-error.show{display:block}
.detail-form input.error,.detail-form textarea.error{border-color:#ef4444;box-shadow:0 0 0 3px rgba(239,68,68,.12)}
.detail-form input.valid,.detail-form textarea.valid{border-color:var(--accent)}
.detail-form .field-clear{position:absolute;right:10px;top:23px;transform:translateY(-50%);
  width:28px;height:28px;border-radius:50%;border:1px solid var(--border);
  background:rgba(255,255,255,.06);color:var(--text-dim);cursor:pointer;
  display:none;align-items:center;justify-content:center;padding:0}
.detail-form .field-clear:hover{background:rgba(245,185,66,.16);color:var(--accent);border-color:var(--accent)}
.detail-form .field-clear.show{display:flex}
.detail-form input[name="contact"]{padding-right:48px}
</style>
<script>
/* Общие правила валидации формы (как на главной) + маска телефона РБ/РФ + крестик «любой формат» */
(function(){
  var f=document.getElementById('detailForm'); if(!f) return;
  var name=f.querySelector('[name="name"]'), el=f.querySelector('[name="contact"]'), msg=f.querySelector('[name="message"]');
  if(!name||!el||!msg) return;
  var PH='Telegram или телефон', free=false, G={'375':[2,3,2,2],'7':[3,3,2,2]};
  window.__contactMaskOff=false;

  function wrap(inp,txt){
    var w=document.createElement('span'); w.className='field-wrap';
    inp.parentNode.insertBefore(w,inp); w.appendChild(inp);
    var e=document.createElement('span'); e.className='field-error'; e.textContent=txt;
    w.appendChild(e); return e;
  }
  var eName=wrap(name,'Минимум 2 символа');
  var eContact=wrap(el,'Введите корректный номер телефона или @username');
  var eMsg=wrap(msg,'Минимум 10 символов');

  function isUser(v){ return v.indexOf('@')>-1 || /[A-Za-zА-Яа-я]/.test(v); }
  function fmt(v){
    if(!v) return '';
    if(isUser(v)) return v;
    var t=v.trim();
    if(t==='+') return '+';
    var d=v.replace(/\D/g,'');
    if(!d) return '';
    if(d==='8') return '8';
    var plus=t.charAt(0)==='+', cc, rest;
    if(d.indexOf('375')===0){cc='375';rest=d.slice(3);}
    else if(d.charAt(0)==='7'){cc='7';rest=d.slice(1);}
    else if(!plus){
      if(d.indexOf('80')===0){cc='375';rest=d.slice(2);}
      else if(d.charAt(0)==='8'){cc='7';rest=d.slice(1);}
      else if(d.charAt(0)==='9'){cc='7';rest=d;}
      else {cc='375';rest=d;}
    } else { return v; }
    var g=G[cc],parts=[],i=0;
    for(var k=0;k<g.length&&i<rest.length;k++){parts.push(rest.substr(i,g[k]));i+=g[k];}
    var s='+'+cc;
    if(parts[0]!==undefined){s+=' ('+parts[0];if(parts[0].length===g[0])s+=')';}
    if(parts[1]!==undefined)s+=' '+parts[1];
    if(parts[2]!==undefined)s+='-'+parts[2];
    if(parts[3]!==undefined)s+='-'+parts[3];
    return s;
  }
  function apply(){
    if(free||isUser(el.value)) return;
    var old=el.value, pos=el.selectionStart||old.length, atEnd=pos>=old.length;
    var out=fmt(old);
    if(out===el.value) return;
    el.value=out;
    if(atEnd){ try{ el.setSelectionRange(out.length,out.length); }catch(e){} return; }
    var before=old.slice(0,pos).replace(/\D/g,'').length, idx=0, c=0;
    while(idx<out.length&&c<before){ if(/\d/.test(out.charAt(idx))) c++; idx++; }
    try{ el.setSelectionRange(idx,idx); }catch(e){}
  }

  var clr=document.createElement('button');
  clr.type='button'; clr.className='field-clear';
  clr.setAttribute('aria-label','Убрать маску и ввести номер в любом формате');
  clr.title='Убрать маску — ввести номер как удобно';
  clr.innerHTML='<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  el.parentNode.appendChild(clr);
  function syncClear(){ clr.classList.toggle('show', el.value.length>0); }
  clr.addEventListener('click',function(){ free=true; window.__contactMaskOff=true;
    el.value=''; el.placeholder='Номер в любом формате'; el.focus(); syncClear(); });
  el.addEventListener('input',function(){ apply(); syncClear(); });
  el.addEventListener('change',syncClear);
  el.addEventListener('blur',function(){
    if(free){ if(!el.value.trim()){ free=false; window.__contactMaskOff=false; el.placeholder=PH; } return; }
    if(isUser(el.value)) return;
    if(/^\+?(375|7)?$/.test(el.value.trim())) el.value='';
    else el.value=fmt(el.value);
    syncClear();
  });
  el.setAttribute('autocomplete','tel');
  syncClear();

  function mark(inp,err,ok,bad){ inp.classList.remove('error','valid');
    err.classList.remove('show');
    if(ok) inp.classList.add('valid'); else if(bad){ inp.classList.add('error'); err.classList.add('show'); } }
  function validate(){
    var ok=true;
    var nv=name.value.trim();
    if(nv.length<2){ mark(name,eName,false,true); ok=false; } else mark(name,eName,true,false);
    var cv=el.value.trim(), cdig=cv.replace(/\D/g,'');
    var okC = window.__contactMaskOff
      ? (cdig.length>=7 || (cv.indexOf('@')===0&&cv.length>=4))
      : ((cv.indexOf('@')===0&&cv.length>=4) ||
         (cv.indexOf('+')===0&&((cdig.indexOf('375')===0&&cdig.length===12)||(cdig.indexOf('7')===0&&cdig.length===11))));
    if(!okC){ mark(el,eContact,false,true); ok=false; } else mark(el,eContact,true,false);
    var mv=msg.value.trim();
    if(mv && mv.length<10){ mark(msg,eMsg,false,true); ok=false; }
    else mark(msg,eMsg,!!mv,false);
    return ok;
  }
  var orig=window.submitDetailForm;
  window.submitDetailForm=function(e){
    if(!validate()){ if(e&&e.preventDefault) e.preventDefault(); return false; }
    return orig.apply(this,arguments);
  };
  f.setAttribute('novalidate','');
})();
</script>
</body>
</html>'''

for a in AUTOMATIONS:
    features_html = '\n'.join(f'      <li>{f}</li>' for f in a['features'])
    html = CSS_TEMPLATE.format(
        title=a['title'], slug=a['slug'], emoji=a['emoji'], desc=a['desc'],
        tag=a['tag'], tag_class=a.get('tag_class','solution'),
        tech=a['tech'], features_html=features_html, how=a['how']
    )
    path = f'/root/.openclaw/workspace/landing-bot/automations/{a["slug"]}.html'
    with open(path, 'w') as f:
        f.write(html)

print(f'Generated {len(AUTOMATIONS)} detail pages')
