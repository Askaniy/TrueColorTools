""" Localization file, contains almost all the strings used """


# Menu bar
gui_menu = {
    'en': 'Menu',
    'ru': 'Меню',
    'de': 'Menü',
    'ar': 'القائمة'
}
gui_ref = {
    'en': 'References',
    'ru': 'Источники',
    'de': 'Quellen',
    'ar': 'مراجع'
}
gui_info = {
    'en': 'Info',
    'ru': 'О программе',
    'de': 'Info',
    'ar': 'معلومات'
}
link = 'github.com/Askaniy/TrueColorTools'
auth_info = {
    'en': 'Askaniy Anpilogov, 2020-2026',
    'ru': 'Асканий Анпилогов, 2020-2026',
    'de': 'Askaniy Anpilogov, 2020-2026',
    'ar': 'أسكاني أنبيلوغوف، 2020-2026'
}
gui_exit = {
    'en': 'Exit',
    'ru': 'Выход',
    'de': 'Schließen',
    'ar': 'خروج'
}
gui_language = {
    'en': 'Language',
    'ru': 'Язык',
    'de': 'Sprache',
    'ar': 'اللغة'
}
langs = {
    'English': 'en',
    'Русский': 'ru',
    'Deutsch': 'de',
    'العربية': 'ar'
}
# Whether each supported language uses right-to-left layout.
lang_rtl = {
    'en': False,
    'ru': False,
    'de': False,
    'ar': True,
}
gui_no_data_message = {
    'en': 'You need to load the database to get this data.',
    'ru': 'Вам нужно загрузить базу данных для получения этих данных.',
    'de': 'Sie müssen die Datenbank laden, um diese Daten abzurufen.',
    'ar': 'تحتاج إلى تحميل قاعدة البيانات للحصول على هذه البيانات.'
}

# Settings sidebar
gui_settings = {
    'en': 'Settings',
    'ru': 'Параметры',
    'de': 'Einstellungen',
    'ar': 'الإعدادات'
}
gui_color_space = {
    'en': 'Color space',
    'ru': 'Цветовое пространство',
    'de': 'Farbraum',
    'ar': 'مساحة لونية'
}
gui_color_space_tooltip = {
    'en': 'Color space defines color range, encodes the technical capabilities of the display',
    'ru': 'Цветовое пространство определяет диапазон цветов, кодирует технические возможности дисплея',
    'de': 'Der Farbraum definiert den Farbbereich und kodiert die technischen Möglichkeiten des Bildschirms',
    'ar': 'تحدد المساحة اللونية نطاق الألوان وترمز إلى القدرات التقنية للشاشة'
}
gui_chromatic_adaptation = {
    'en': 'Chromatic adaptation',
    'ru': 'Хроматическая адаптация',
    'de': 'Chromatische Anpassung',
    'ar': 'التكيف اللوني'
}
gui_chromatic_adaptation_tooltip = {
    'en': 'Assigns white to the selected white point, calibrates by the sensitivity of the cones',
    'ru': 'Назначает белой выбранную точку белого, калибруя по чувствительности колбочек',
    'de': 'Weist dem ausgewählten Weißpunkt Weiß zu, kalibriert nach der Empfindlichkeit der Zapfen',
    'ar': 'يعين الأبيض للنقطة البيضاء المحددة، ويعاير حسب حساسية المخاريط'
}
gui_gamma_correction = {
    'en': 'Gamma correction',
    'ru': 'Гамма-коррекция',
    'de': 'Gammakorrektur',
    'ar': 'تصحيح غاما'
}
gui_gamma_correction_tooltip = {
    'en': 'Gamma correction models the nonlinearity of the human eye’s perception of luminance',
    'ru': 'Гамма-коррекция моделирует нелинейность восприятия яркости человеческим глазом',
    'de': 'Die Gammakorrektur modelliert die Nichtlinearität der Helligkeitswahrnehmung durch das menschliche Auge',
    'ar': 'يحاكي تصحيح جاما اللاخطية في إدراك العين البشرية للسطوع'
}
#gui_brightness = {
#    'en': 'Brightness',
#    'ru': 'Яркость',
#    'de': 'Helligkeit',
#    'ar': 'السطوع'
#}
gui_maximize = {
    'en': 'Maximize brightness',
    'ru': 'Максимизировать яркость',
    'de': 'Helligkeit maximieren',
    'ar': 'تعظيم السطوع'
}
gui_maximize_tooltip = {
    'en': 'Normalizes brightness by dividing all color values by the maximum value',
    'ru': 'Нормализует яркость, деля все значения цвета на максимальное из них',
    'de': 'Normalisiert die Helligkeit durch Division aller Farbwerte durch den Maximalwert',
    'ar': 'يُطبّع السطوع عن طريق قسمة جميع قيم الألوان على القيمة القصوى'
}
gui_scale_factor = {
    'en': 'Scale factor',
    'ru': 'Умножить на',
    'de': 'Helligkeitsfaktor',
    'ar': 'معامل القياس'
}
gui_scale_factor_tooltip = {
    'en': 'Multiplies the values of the output by a constant',
    'ru': 'Умножает значения вывода на константу',
    'de': 'Multipliziert die Werte der Ausgabe mit einer Konstante',
    'ar': 'يضرب قيم المخرجات في ثابت'
}
gui_albedo_mode = {
    'en': 'Albedo mode',
    'ru': 'Режим альбедо',
    'de': 'Albedo-Modus',
    'ar': 'وضع العاكسية'
}
gui_geom = {
    'en': 'geometric albedo',
    'ru': 'геом. альбедо',
    'de': 'geometrische Albedo',
    'ar': 'العاكسية الهندسية'
}
gui_geom_tooltip = {
    'en': 'Flux ratio to the Lambertian disk flux with the same cross-sectional area at a phase angle of 0°',
    'ru': 'Отношение потока к потоку ламбертового диска с той же площадью сечения при фазовом угле 0°',
    'de': 'Flussverhältnis zum Lambertschen Strahler mit gleicher Querschnittsfläche bei einem Phasenwinkel von 0°',
    'ar': 'نسبة التدفق إلى تدفق قرص لامبرت بنفس مساحة المقطع العرضي عند زاوية طور قدرها 0°'
}
gui_sphe = {
    'en': 'spherical albedo',
    'ru': 'сфер. альбедо',
    'de': 'sphärische Albedo',
    'ar': 'العاكسية الكروية'
}
gui_sphe_tooltip = {
    'en': 'Ratio of scattered light to incident light in all directions',
    'ru': 'Отношение рассеянного света к падающему по всем направлением',
    'de': 'Verhältnis von gestreutem zu einfallendem Licht über alle Richtungen',
    'ar': 'نسبة الضوء المشتت إلى الضوء الساقط في جميع الاتجاهات'
}
gui_sun_multiply = {
    'en': 'Multiply by Solar spectrum',
    'ru': 'Умножить на спектр Солнца',
    'de': 'Mit Sonnenspektrum multiplizieren',
    'ar': 'الضرب في الطيف الشمسي'
}
gui_sun_multiply_tooltip = {
    'en': 'Simulates the reflection of sunlight by multiplying albedo (I/F) by the Solar spectrum',
    'ru': 'Моделирует отражение солнечного света, умножая альбедо (I/F) на спектр Солнца',
    'de': 'Simuliert die Reflexion des Sonnenlichts durch Multiplikation der Albedo (I/F) mit dem Sonnenspektrum',
    'ar': 'يحاكي انعكاس ضوء الشمس عن طريق ضرب البياض (I/F) في الطيف الشمسي'
}
gui_show_color_uncertainty = {
    'en': 'Show color uncertainty',
    'ru': 'Показывать ошибку цвета',
    'de': 'Farbunsicherheit anzeigen',
    'ar': 'إظهار عدم اليقين في اللون'
}
#gui_interp = {
#    'en': ['Interpolator/extrapolator', 'old', 'new'],
#    'ru': ['Интер/экстраполятор', 'старый', 'новый'],
#    'de': ['Interpolation/Extrapolation', 'alt', 'neu'],
#    'ar': ['مستكمل داخلي خارجي', 'قديم', 'جديد']
#}
gui_color_details = {
    'en': 'Color details',
    'ru': 'Детали цвета',
    'de': 'Farbdetails',
    'ar': 'تفاصيل اللون'
}
gui_color_depth = {
    'en': 'Color depth (bit)',
    'ru': 'Глубина цвета',
    'de': 'Farbtiefe (bit)',
    'ar': 'عمق اللون (بت)'
}
gui_rnd = {
    'en': 'Decimal places',
    'ru': 'Округление',
    'de': 'Dezimalstellen',
    'ar': 'المنازل العشرية'
}
gui_copy_html_color = {
    'en': 'Copy HTML color code',
    'ru': 'Скопировать HTML-код',
    'de': 'HTML-Farbcode kopieren',
    'ar': 'نسخ رمز لون HTML'
}
gui_show_color_details = {
    'en': 'Show color details',
    'ru': 'Показать детали цвета',
    'de': 'Farbdetails anzeigen',
    'ar': 'إظهار تفاصيل اللون'
}
gui_color_details_note = {
    'en': 'These settings apply to exported tables and text.',
    'ru': 'Эти настройки применяются к экспортируемым таблицам и тексту.',
    'de': 'Diese Einstellungen gelten für exportierte Tabellen und Texte.',
    'ar': 'تنطبق هذه الإعدادات على الجداول والنصوص المصدّرة.'
}
gui_close = {
    'en': 'Close',
    'ru': 'Закрыть',
    'de': 'Schließen',
    'ar': 'إغلاق'
}
gui_html_color = {
    'en': 'HTML color:',
    'ru': 'Цвет HTML:',
    'de': 'HTML-Farbe:',
    'ar': 'لون HTML:'
}
gui_r_channel = {
    'en': 'R channel:',
    'ru': 'Канал R:',
    'de': 'R-Kanal:',
    'ar': 'قناة R:'
}
gui_g_channel = {
    'en': 'G channel:',
    'ru': 'Канал G:',
    'de': 'G-Kanal:',
    'ar': 'قناة G:'
}
gui_b_channel = {
    'en': 'B channel:',
    'ru': 'Канал B:',
    'de': 'B-Kanal:',
    'ar': 'قناة B:'
}

#gui_input = {
#    'en': 'Input data',
#    'ru': 'Входные данные',
#    'de': 'Eingaben',
#    'ar': 'بيانات الإدخال'
#}
gui_output = {
    'en': 'Output',
    'ru': 'Результат',
    'de': 'Ergebnisse',
    'ar': 'المخرجات'
}
gui_tabs = {
    'en': ['Database viewer', 'Image processing', 'Blackbody & Redshifts', 'Filter catalog'],
    'ru': ['Просмотр базы спектров', 'Обработка изображений', 'АЧТ и красные смещения', 'Каталог фильтров'],
    'de': ['Datenbank-Viewer', 'Bildverarbeitung', 'Schwarzkörper & Rotverschiebung', 'Filterkatalog'],
    'ar': ['عارض قاعدة البيانات', 'معالجة الصور', 'الجسم الأسود والانزياح نحو الأحمر', 'كتالوج المرشحات']
}

# Tab 1 - Database viewer
#gui_database = {
#    'en': 'Database',
#    'ru': 'База данных',
#    'de': 'Datenbank',
#    'ar': 'قاعدة البيانات'
#}
gui_load = {
    'en': 'Load the database',
    'ru': 'Загрузить базу данных',
    'de': 'Datenbank laden',
    'ar': 'تحميل قاعدة البيانات'
}
gui_reload = {
    'en': 'Reload the database',
    'ru': 'Перезагрузить базу данных',
    'de': 'Aktualisieren',
    'ar': 'إعادة تحميل قاعدة البيانات'
}
gui_tag_filter = {
    'en': 'Filter by category',
    'ru': 'Фильтр по категории',
    'de': 'Nach Kategorie filtern',
    'ar': 'تصفية حسب الفئة'
}
gui_search = {
    'en': 'Global search',
    'ru': 'Глобальный поиск',
    'de': 'Globale Suche',
    'ar': 'بحث شامل'
}
gui_blank_note = {
    'en': '',
    'ru': '',
    'de': '',
    'ar': ''
}
gui_no_albedo = {
    'en': 'Note: No albedo data.',
    'ru': 'Прим.: Нет данных об альбедо.',
    'de': 'Hinweis: Keine Albedodaten.',
    'ar': 'ملاحظة: لا توجد بيانات العاكسية.'
}
gui_estimated = {
    'en': 'Note: The albedo is estimated.',
    'ru': 'Прим.: Данное альбедо — теор. оценка.',
    'de': 'Hinweis: Die Albedo ist eine Schätzung.',
    'ar': 'ملاحظة: العاكسية مقدرة.'
}
gui_rgb = {
    'en': 'RGB color:',
    'ru': 'Цвет RGB:',
    'de': 'RGB-Farbe:',
    'ar': 'لون RGB:'
}
gui_in_filter = {
    'en': 'in filter',
    'ru': 'в фильтре',
    'de': 'im Filter',
    'ar': 'في المرشح'
}
gui_spectral_plot = {
    'en': 'Show the spectral plot',
    'ru': 'Показать спектральный график',
    'de': 'Spektraldiagramm anzeigen',
    'ar': 'إظهار المخطط الطيفي'
}
gui_pin = {
    'en': 'Pin the spectrum',
    'ru': 'Закрепить спектр',
    'de': 'Aktuelles Spektrum beibehalten',
    'ar': 'تثبيت الطيف'
}
#gui_unpin = {
#    'en': 'Unpin the spectrum plot',
#    'ru': 'Открепить график спектра',
#    'de': 'Freigabe des Spektrumsdiagramms',
#    'ar': 'إلغاء تثبيت مخطط الطيف'
#}
gui_clear = {
    'en': 'Clear the plot',
    'ru': 'Очистить график',
    'de': 'Plot löschen',
    'ar': 'مسح الرسم البياني'
}
gui_export2text = {
    'en': 'Export category to text',
    'ru': 'Экспортировать в текст',
    'de': 'Kategorie als Text exportieren',
    'ar': 'تصدير الفئة إلى نص'
}
gui_export2table = {
    'en': 'Export category to table',
    'ru': 'Экспортировать в таблицу',
    'de': 'Kategorie als Tabelle exportieren',
    'ar': 'تصدير الفئة إلى جدول'
}
gui_save = {
    'en': 'Save',
    'ru': 'Сохранить',
    'de': 'Speichern',
    'ar': 'حفظ'
}
gui_col = {
    'en': ['Red', 'Green', 'Blue', '| Object'],
    'ru': ['Красный', 'Зелёный', 'Синий', '| Объект'],
    'de': ['Rot', 'Grün', 'Blau', '| Objekt'],
    'ar': ['أحمر', 'أخضر', 'أزرق', '| الجرم']
}

# Color table
table_title = {
    'en': ['The “', '” category color table'],
    'ru': ['Таблица цветов для категории «', '»'],
    'de': ['Farbtabelle der Kategorie „', '“'],
    'ar': ['جدول ألوان فئة "', '"']
}
table_no_albedo = {
    'en': 'no albedo',
    'ru': 'нет альбедо',
    'de': 'keine Albedo',
    'ar': 'بلا عاكسية'
}
table_estimated = {
    'en': 'estimated albedo',
    'ru': 'оценка альбедо',
    'de': 'geschätzte Albedo',
    'ar': 'عاكسية مقدرة'
}
table_brightness_mode = {
    'en': 'Brightness mode',
    'ru': 'Режим яркости',
    'de': 'Helligkeitsmodus',
    'ar': 'وضع السطوع'
}
table_chromaticity = {
    'en': 'chromaticity',
    'ru': 'цветность',
    'de': 'Farbton',
    'ar': 'اللونية'
}
table_scale_factor = {
    'en': 'Brightness scale factor',
    'ru': 'Множитель яркости',
    'de': 'Helligkeitsfaktor',
    'ar': 'معامل مقياس السطوع'
}
table_sun_multiply = {
    'en': 'Contains the reflected Solar spectrum',
    'ru': 'Содержит отражённый солнечный спектр',
    'de': 'Enthält das reflektierte Sonnenspektrum',
    'ar': 'يحتوي على الطيف الشمسي المنعكس'
}
table_notes = {
    'en': 'Notes',
    'ru': 'Примечания',
    'de': 'Anmerkungen',
    'ar': 'ملاحظات'
}
table_info = {
    'en': 'Info',
    'ru': 'Информация',
    'de': 'Info',
    'ar': 'معلومات'
}
table_objects_number = {
    'en': 'objects displayed',
    'ru': 'объектов показано',
    'de': 'Objekte werden angezeigt',
    'ar': 'الأجرام المعروضة'
}
table_bool_indicator = {
    'en': ('off', 'on'),
    'ru': ('выкл', 'вкл'),
    'de': ('Inaktiv', 'Aktiv'),
    'ar': ('إيقاف', 'تشغيل')
}

# Tab 2 - Image processing
gui_step1 = {
    'en': 'Choose the input data type',
    'ru': 'Выберите формат вводимых данных',
    'de': 'Eingabe-Datentyp auswählen',
    'ar': 'اختر نوع بيانات الإدخال'
}
gui_datatype = {
    'en': ['Multiband image', 'RGB image', 'Spectral cube'],
    'ru': ['Многоканальное изображение', 'RGB изображение', 'Спектральный куб'],
    'de': ['Multiband Aufnahme', 'RGB-Bild', 'Spektralwürfel'],
    'ar': ['صورة متعددة النطاقات', 'صورة RGB', 'مكعب طيفي']
}
gui_RGBcolors = {
    'en': ['Blue channel', 'Green channel', 'Red channel'],
    'ru': ['Синий канал', 'Зелёный канал', 'Красный канал'],
    'de': ['Blauer Kanal', 'Grüner Kanal', 'Roter Kanal'],
    'ar': ['القناة الزرقاء', 'القناة الخضراء', 'القناة الحمراء']
}
gui_step2 = {
    'en': 'Match several filters with data',
    'ru': 'Соотнесите фильтры с данными',
    'de': 'Mehrere Filter an Daten anpassen',
    'ar': 'مطابقة عدة مرشحات مع البيانات'
}
gui_browse = {
    'en': 'Browse',
    'ru': 'Обзор',
    'de': 'Durchsuchen',
    'ar': 'تصفح'
}
gui_band = {
    'en': 'Band',
    'ru': 'Канал',
    'de': 'Band',
    'ar': 'نطاق'
}
gui_filter_or_nm = {
    'en': 'Filter ID or nm',
    'ru': 'ID фильтра или нм',
    'de': 'Filter-ID oder nm',
    'ar': 'معرف المرشح أو نم'
}
gui_evaluate = {
    'en': 'Evaluate',
    'ru': 'Выполнить',
    'de': 'Auswerten von',
    'ar': 'تقييم'
}
gui_evaluate_tooltip = {
    'en': 'Apply a function to the brightness values (x), written in Python syntax',
    'ru': 'Применить функцию к значениям яркости (x), используется синтаксис Python',
    'de': 'Wende Funktion auf Helligkeitswerte (x) an, in Python Syntax geschrieben',
    'ar': 'تطبيق دالة على قيم السطوع (x)، مكتوبة بصيغة بايثون'
}
gui_sun_divide = {
    'en': 'Divide by Solar spectrum',
    'ru': 'Делить на спектр Солнца',
    'de': 'Division durch Sonnenspektrum',
    'ar': 'القسمة على الطيف الشمسي'
}
gui_sun_divide_tooltip = {
    'en': 'Removes the reflected color of the Sun, leaves the radiance factor (I/F)',
    'ru': 'Убирает отражённый цвет Солнца, оставляет отражательную способность (I/F)',
    'de': 'Entfernt die reflektierte Farbe der Sonne und belässt den Strahlungsfaktor (I/F)',
    'ar': 'يزيل اللون المنعكس للشمس، ويُبقي على عامل الإشعاعية (I/F)'
}
gui_photons = {
    'en': 'Photon counter',
    'ru': 'Счётчик фотонов',
    'de': 'Photonenzähler',
    'ar': 'عداد الفوتونات'
}
gui_photons_tooltip = {
    'en': 'Converts the photon spectral density of the input data into the desired energy density',
    'ru': 'Переводит спектральную плотность фотонов входных данных в требуемую энергетическую',
    'de': 'Wandelt die Photonenspektraldichte der Eingangsdaten in die gewünschte Energiedichte um',
    'ar': 'يحول الكثافة الطيفية للفوتونات لبيانات الإدخال إلى كثافة الطاقة المطلوبة'
}
#gui_autoalign = {
#    'en': 'Align image bands (β)',
#    'ru': 'Совместить изображения (β)',
#    'de': 'Bildbänder ausrichten (β)',
#    'ar': 'محاذاة نطاقات الصورة (β)'
#}
gui_upscale = {
    'en': 'Upscale small images',
    'ru': 'Увеличить небольшие изображения',
    'de': 'Kleine Bilder vergrößern',
    'ar': 'تكبير الصور الصغيرة'
}
gui_upscale_tooltip = {
    'en': 'Multiplies width and height by integer times to the preview size (no interpolation)',
    'ru': 'Умножает ширину и высоту в целое число раз до размера превью (без интерполяции)',
    'de': 'Multipliziert Breite und Höhe mit ganzzahligen Werten auf die Vorschaugröße (keine Interpolation)',
    'ar': 'يضرب العرض والارتفاع بأعداد صحيحة للوصول إلى حجم المعاينة (دون استكمال داخلي)'
}
gui_chunks = {
    'en': 'Maximum chunk size (in megapixels)',
    'ru': 'Макс. размер фрагмента (в мегапикселях)',
    'de': 'Maximale Chunkgröße (in Megapixeln)',
    'ar': 'الحد الأقصى لحجم الجزء (بالميغابكسل)'
}
gui_chunks_tooltip = {
    'en': 'Prevents RAM overflow; value to optimize based on Task Manager readings',
    'ru': 'Предотвращает переполнение ОЗУ; число оптимизировать по показаниям Диспетчера задач',
    'de': 'Verhindert RAM-Überlauf; optimiert den Wert anhand der Messwerte des Task-Managers',
    'ar': 'يمنع امتلاء الذاكرة العشوائية؛ اضبط هذه القيمة بناءً على قراءات مدير المهام'
}
gui_slope_bounds = {
    'en': 'Edge slope bounds',
    'ru': 'Границы наклона края',
    'de': 'Steigungsgrenzen',
    'ar': 'حدود منحدر الحافة'
}
gui_slope_bounds_tooltip = {
    'en': 'Minimum and maximum log-log slope of spectral edge extrapolation; suppresses outliers on noisy cube edges (-inf/inf cancel a bound)',
    'ru': 'Минимальный и максимальный наклон в лог-лог шкале при экстраполяции краёв спектра; подавляет выбросы на шумных краях куба (-inf/inf снимают ограничение)',
    'de': 'Minimale und maximale Steigung im log-log-Maßstab bei der Extrapolation von Spektralrändern; unterdrückt Ausreißer an verrauschten Würfelrändern (-inf/inf hebt eine Grenze auf)',
    'ar': 'الحد الأدنى والحد الأقصى لمنحدر المقياس اللوغاريتمي في استقراء حواف الطيف؛ يمنع القيم الشاذة على حواف المكعب المزعجة (-inf/inf يلغي الحد)'
}
gui_preview = {
    'en': 'Show preview',
    'ru': 'Предпросмотр',
    'de': 'Vorschau anzeigen',
    'ar': 'إظهار المعاينة'
}
gui_process = {
    'en': 'Start processing',
    'ru': 'Обработать',
    'de': 'Bild generieren',
    'ar': 'بدء المعالجة'
}
gui_format = {
    'en': 'Image format',
    'ru': 'Формат изображения',
    'de': 'Bildformat',
    'ar': 'صيغة الصورة'
}


# Tab 3 - Blackbody & Redshifts
gui_temp = {
    'en': 'Temperature [K]',
    'ru': 'Температура [K]',
    'de': 'Temperatur [K]',
    'ar': 'درجة الحرارة [K]'
}
gui_velocity = {
    'en': 'Velocity [c]',
    'ru': 'Скорость [c]',
    'de': 'Geschwindigkeit [c]',
    'ar': 'السرعة [c]'
}
gui_vII = {
    'en': 'Escape vel. [c]',
    'ru': 'II косм. ск. [c]',
    'de': 'Fluchtgeschw. [c]',
    'ar': 'سرعة الإفلات [c]'
}
gui_exposure_settings = {
    'en': 'Exposure settings',
    'ru': 'Настройки экспозиции',
    'de': 'Belichtungseinstellungen',
    'ar': 'إعدادات التعريض'
}
gui_radiance = {
    'en': 'Radiance of surface:',
    'ru': 'Поверхностная яркость:',
    'de': 'Strahlungsdichte der Oberfläche:',
    'ar': 'إشعاعية السطح:'
}
gui_overexposure_limit = {
    'en': 'Clipping level (overexposure):',
    'ru': 'Уровень клиппинга (переэкспозиция):',
    'de': 'Clipping-Grenze (Überbelichtung):',
    'ar': 'مستوى الاقتصاص (التعريض الزائد):'
}
gui_dimension = {
    'en': 'W/(m²·sr)',
    'ru': 'Вт/(м²·ср)',
    'de': 'W/(m²·sr)',
    'ar': 'W/(m²·sr)'
}


# Tab 4 - Filter catalog

gui_select_facility = {
    'en': '1. Select a facility',
    'ru': '1. Выберите установку',
    'de': '1. Einrichtung auswählen',
    'ar': '1. اختر منشأة'
}
gui_select_instrument = {
    'en': '2. Select an instrument',
    'ru': '2. Выберите инструмент',
    'de': '2. Instrument auswählen',
    'ar': '2. اختر أداة'
}
gui_select_band = {
    'en': '3. Select a band',
    'ru': '3. Выберите полосу',
    'de': '3. Band auswählen',
    'ar': '3. اختر نطاقا'
}
gui_copy_filter_id = {
    'en': '4. Copy the compound filter ID',
    'ru': '4. Скопируйте составной ID фильтра',
    'de': '4. Zusammengesetzte Filter-ID kopieren',
    'ar': '4. انسخ معرف المرشح المركب'
}

gui_filter_preview = {
    'en': 'Filter profile preview',
    'ru': 'Превью профиля фильтра',
    'de': 'Filterprofil-Vorschau',
    'ar': 'معاينة ملف تعريف المرشح'
}
gui_svo_status = {
    'en': 'SVO FPS status:',
    'ru': 'Статус SVO FPS:',
    'de': 'SVO FPS-Status:',
    'ar': 'حالة خدمة SVO FPS:'
}
gui_offline = {
    'en': 'Offline',
    'ru': 'Недоступен',
    'de': 'Offline',
    'ar': 'غير متصل'
}
gui_up_to_date = {
    'en': 'Up-to-date',
    'ru': 'Актуально',
    'de': 'Aktuell',
    'ar': 'محدث'
}
svo_fps_full_name = 'Spanish Virtual Observatory Filter Profile Service'

# Plots
plot_window_title = {
    'en': 'Spectral plot',
    'ru': 'Спектральный график',
    'de': 'Spektraldiagramm',
    'ar': 'مخطط طيفي'
}
#spectral_plot = {
#    'en': 'Energy spectral density / albedo',
#    'ru': 'Спектральная плотность энергии / альбедо',
#    'de': 'Spektrale Energiedichte / Albedo',
#    'ar': 'الكثافة الطيفية للطاقة / العاكسية'
#}
limit_to_vis = {
    'en': 'Limit to visible range',
    'ru': 'Только видимый диапазон',
    'de': 'Sichtbarer Spektralbereich', # Auf sichtbaren Spektralbereich begrenzen,
    'ar': 'الاقتصار على النطاق المرئي'
}
normalize = {
    'en': 'Normalize at 550 nm',
    'ru': 'Нормализовать по 550 нм',
    'de': 'Normalisieren bei 550 nm',
    'ar': 'تطبيع عند 550 نم'
}
light_theme = {
    'en': 'Light theme',
    'ru': 'Светлая тема',
    'de': 'Heller Modus',
    'ar': 'المظهر الفاتح'
}
xaxis_text = {
    'en': 'Wavelength, nm',
    'ru': 'Длина волны, нм',
    'de': 'Wellenlänge, nm',
    'ar': 'الطول الموجي، نم'
}
yaxis_text = {
    'en': 'Spectral distribution',
    'ru': 'Спектральное распределение',
    'de': 'Spektrale Verteilung',
    'ar': 'التوزيع الطيفي'
}


# Objects localization
names = {
    # Component of a generic Black Body spectrum name
    'BB with': {'ru': 'АЧТ с', 'de': 'SK mit', 'ar': 'جسم أسود مع'},
    # Component of a generic single-point spectrum name
    'nm': {'ru': 'нм', 'ar': 'نم'},
    # Part of the name to indicate moon status
    'Moon of': {'ru': 'Спутник', 'de': 'Mond von', 'ar': 'قمر تابع لـ'},
    'Satellite of': {'ru': 'Спутник', 'de': 'Satellit von', 'ar': 'تابع لـ'},
    # Constellations
    'Andromedae': {'ru': 'Андромеды', 'ar': 'المرأة المسلسلة'},
    #'Antliae': {'ru': '', 'ar': 'مفرغة الهواء'},
    #'Apodis': {'ru': '', 'ar': 'طائر الفردوس'},
    #'Aquarii': {'ru': '', 'ar': 'الدلو'},
    #'Aquilae': {'ru': '', 'ar': 'العقاب'},
    #'Arae': {'ru': '', 'ar': 'المجمرة'},
    #'Arietis': {'ru': '', 'ar': 'الحمل'},
    #'Aurigae': {'ru': '', 'ar': 'ممسك الأعنة'},
    'Boötis': {'ru': 'Волопаса', 'ar': 'العواء'},
    #'Caeli': {'ru': '', 'ar': 'الإزميل'},
    #'Camelopardalis': {'ru': '', 'ar': 'الزرافة'},
    'Cancri': {'ru': 'Рака', 'ar': 'السرطان'},
    #'Canum Venaticorum': {'ru': '', 'ar': 'السلوقيان'},
    'Canis Majoris': {'ru': 'Большого Пса', 'ar': 'الكلب الأكبر'},
    'Canis Minoris': {'ru': 'Малого Пса', 'ar': 'الكلب الأصغر'},
    #'Capricorni': {'ru': '', 'ar': 'الجدي'},
    #'Carinae': {'ru': '', 'ar': 'الجؤجؤ'},
    #'Cassiopeiae': {'ru': '', 'ar': 'ذات الكرسي'},
    'Centauri': {'ru': 'Центавра', 'ar': 'قنطورس'},
    #'Cephei': {'ru': '', 'ar': 'الملتهب'},
    'Ceti': {'ru': 'Кита', 'ar': 'قيطس'},
    #'Chamaeleontis': {'ru': '', 'ar': 'الحرباء'},
    #'Circini': {'ru': '', 'ar': 'البيكار'},
    'Columbae': {'ru': 'Голубя', 'ar': 'الحمامة'},
    'Comae Berenices': {'ru': 'Волос Вероники', 'ar': 'الذؤابة'},
    #'Coronae Australis': {'ru': '', 'ar': 'الإكليل الجنوبي'},
    #'Coronae Borealis': {'ru': '', 'ar': 'الإكليل الشمالي'},
    #'Corvi': {'ru': '', 'ar': 'الغراب'},
    #'Crateris': {'ru': '', 'ar': 'الباطية'},
    #'Crucis': {'ru': '', 'ar': 'الصليب الجنوبي'},
    'Cygni': {'ru': 'Лебедя', 'ar': 'الدجاجة'},
    #'Delphini': {'ru': '', 'ar': 'الدلفين'},
    'Doradus': {'ru': 'Золотой Рыбы', 'ar': 'أبو سيف'},
    #'Draconis': {'ru': '', 'ar': 'التنين'},
    #'Equulei': {'ru': '', 'ar': 'قطعة الفرس'},
    #'Eridani': {'ru': '', 'ar': 'النهر'},
    #'Fornacis': {'ru': '', 'ar': 'الكور'},
    #'Geminorum': {'ru': '', 'ar': 'التوأمان'},
    #'Gruis': {'ru': '', 'ar': 'الكركي'},
    #'Herculis': {'ru': '', 'ar': 'الجاثي'},
    #'Horologii': {'ru': '', 'ar': 'الساعة'},
    #'Hydrae': {'ru': '', 'ar': 'الشجاع'},
    #'Hydri': {'ru': '', 'ar': 'حية الماء'},
    #'Indi': {'ru': '', 'ar': 'الهندي'},
    'Lacertae': {'ru': 'Ящерицы', 'ar': 'العظاءة'},
    #'Leonis': {'ru': '', 'ar': 'الأسد'},
    #'Leonis Minoris': {'ru': '', 'ar': 'الأسد الأصغر'},
    'Leporis': {'ru': 'Зайца', 'ar': 'الأرنب'},
    #'Librae': {'ru': '', 'ar': 'الميزان'},
    #'Lupi': {'ru': '', 'ar': 'السبع'},
    #'Lyncis': {'ru': '', 'ar': 'الوشق'},
    #'Lyrae': {'ru': '', 'ar': 'القيثارة'},
    #'Mensae': {'ru': '', 'ar': 'الجبل'},
    'Microscopii': {'ru': 'Микроскопа', 'ar': 'المجهر'},
    #'Monocerotis': {'ru': '', 'ar': 'وحيد القرن'},
    #'Muscae': {'ru': '', 'ar': 'الذبابة'},
    #'Normae': {'ru': '', 'ar': 'مسطرة النقاش'},
    #'Octantis': {'ru': '', 'ar': 'الثمن'},
    #'Ophiuchi': {'ru': '', 'ar': 'الحواء'},
    'Orionis': {'ru': 'Ориона', 'ar': 'الصياد'},
    #'Pavonis': {'ru': '', 'ar': 'الطاووس'},
    'Pegasi': {'ru': 'Пегаса', 'ar': 'الفرس الأعظم'},
    #'Persei': {'ru': '', 'ar': 'حامل رأس الغول'},
    #'Phoenicis': {'ru': '', 'ar': 'العنقاء'},
    #'Pictoris': {'ru': '', 'ar': 'آلة المصور'},
    #'Piscium': {'ru': '', 'ar': 'الحوت'},
    #'Piscis Austrini': {'ru': '', 'ar': 'الحوت الجنوبي'},
    #'Puppis': {'ru': '', 'ar': 'الكوثل'},
    #'Pyxidis': {'ru': '', 'ar': 'بيت الإبرة'},
    #'Reticuli': {'ru': '', 'ar': 'الشبكة'},
    #'Sagittae': {'ru': '', 'ar': 'السهم'},
    #'Sagittarii': {'ru': '', 'ar': 'الرامي'},
    'Scorpii': {'ru': 'Скорпиона', 'ar': 'العقرب'},
    #'Sculptoris': {'ru': '', 'ar': 'معمل النحات'},
    #'Scuti': {'ru': '', 'ar': 'الترس'},
    #'Serpentis': {'ru': '', 'ar': 'الحية'},
    #'Sextantis': {'ru': '', 'ar': 'السدس'},
    #'Tauri': {'ru': '', 'ar': 'الثور'},
    #'Telescopii': {'ru': '', 'ar': 'التلسكوب'},
    #'Trianguli': {'ru': '', 'ar': 'المثلث'},
    #'Trianguli Australis': {'ru': '', 'ar': 'المثلث الجنوبي'},
    #'Tucanae': {'ru': '', 'ar': 'الطوقان'},
    #'Ursae Majoris': {'ru': '', 'ar': 'الدب الأكبر'},
    #'Ursae Minoris': {'ru': '', 'ar': 'الدب الأصغر'},
    #'Velorum': {'ru': '', 'ar': 'الشراع'},
    'Virginis': {'ru': 'Девы', 'ar': 'العذراء'},
    #'Volantis': {'ru': '', 'ar': 'السمكة الطائرة'},
    #'Vulpeculae': {'ru': '', 'ar': 'الثعلب'},
    # Stars
    'Adhara': {'ru': 'Адара', 'ar': 'العذارى'},
    'Alchiba': {'ru': 'Альхиба', 'ar': 'الخباء'},
    'Alkaid': {'ru': 'Алькаид', 'ar': 'القائد'},
    'Alphard': {'ru': 'Альфард', 'ar': 'الفرد'},
    'Alsephina': {'ru': 'Альсефина', 'ar': 'السفينة'},
    'Altair': {'ru': 'Альтаир', 'ar': 'النسر الطائر'},
    'Alsafi': {'ru': 'Альсафи', 'ar': 'الصافي'},
    'Ankaa': {'ru': 'Анкаа', 'ar': 'العنقاء'},
    'Arcturus': {'ru': 'Арктур', 'de': 'Arkturus', 'ar': 'السماك الرامح'},
    'Avior': {'ru': 'Авиор', 'ar': 'تدوير السفينة'},
    'Barnard’s Star': {'ru': 'Звезда Барнарда', 'de': 'Barnards Stern', 'ar': 'نجم برنارد'},
    'Bellatrix': {'ru': 'Беллатрикс', 'ar': 'الناجذ'},
    'Betelgeuse': {'ru': 'Бетельгейзе', 'de': 'Beteigeuze', 'ar': 'منكب الجوزاء'},
    'Canopus': {'ru': 'Канопус', 'ar': 'سهيل'},
    'Crab Pulsar': {'ru': 'Пульсар в Крабе', 'de': 'Krebspulsar', 'ar': 'نباض السرطان'},
    'Debris disk of AU Microscopii': {'ru': 'Осколочный диск AU Микроскопа', 'de': 'Trümmerscheibe von AU Microscopii', 'ar': 'قرص الحطام AU المجهر'},
    'Gacrux': {'ru': 'Гакрукс', 'ar': 'غاما نعيم'},
    'Geminga': {'ru': 'Геминга', 'ar': 'نباض التوأمان'},
    'Gliese': {'ru': 'Глизе', 'ar': 'غليزا'},
    'Miaplacidus': {'ru': 'Миаплацидус', 'ar': 'المياه الساكنة'},
    'Mimosa': {'ru': 'Мимоза', 'ar': 'نير النعيم الثاني'},
    'Mira': {'ru': 'Мира', 'ar': 'الأعجوبة'},
    'Mirzam': {'ru': 'Мирцам', 'de': 'Murzim', 'ar': 'مرزم العبور'},
    'Procyon': {'ru': 'Процион', 'de': 'Prokyon', 'ar': 'الشعرى الشامية'},
    'Proxima Centauri': {'ru': 'Проксима Центавра', 'ar': 'قنطورس الأقرب'},
    'Ran': {'ru': 'Ран', 'ar': 'ران'},
    'Rigel': {'ru': 'Ригель', 'ar': 'رجل الجوزاء'},
    'Sceptrum': {'ru': 'Скип', 'ar': 'صولجان'},
    'Sirius': {'ru': 'Сириус', 'ar': 'الشعرى اليمانية'},
    'Suhail': {'ru': 'Сухайль', 'ar': 'سهيل الوزن'},
    'Titawin': {'ru': 'Титавин', 'ar': 'تطوان'},
    'van Maanen 2': {'ru': 'ван Маанен 2', 'ar': 'فان مانن 2'},
    'Vega': {'ru': 'Вега', 'de': 'Wega', 'ar': 'النسر الواقع'},
    'Vela Pulsar': {'ru': 'Пульсар в Парусах', 'de': 'Vela-Pulsar', 'ar': 'نباض الشراع'},
    'Wezen': {'ru': 'Везен', 'ar': 'الوزن'},
    'Yildun': {'ru': 'Йильдун', 'ar': 'يلدز'},
    'YZ Canis Minoris with flare IF3': {'ru': 'YZ Малого Пса со вспышкой IF3', 'de': 'YZ Canis Minoris mit Flare IF3', 'ar': 'YZ الكلب الأصغر مع التوهج IF3'},
    'Flare IF3 of YZ Canis Minoris': {'ru': 'Вспышка IF3 на YZ Малого Пса', 'de': 'Flare IF3 von YZ Canis Minoris', 'ar': 'التوهج IF3 لـ YZ الكلب الأصغر'},
    # Star types
    'Wolf-Rayet stars': {'ru': 'Звёзды Вольфа — Райе', 'de': 'Wolf-Rayet-Sterne', 'ar': 'نجوم وولف-رايت'},
    'White dwarfs': {'ru': 'Белые карлики', 'de': 'Weiße Zwerge', 'ar': 'الأقزام البيضاء'},
    # Solar system
    'Sun': {'ru': 'Солнце', 'de': 'Sonne', 'ar': 'الشمس'},
    'Mercury': {'ru': 'Меркурий', 'de': 'Merkur', 'ar': 'عطارد'},
    'Venus': {'ru': 'Венера', 'ar': 'الزهرة'},
    'Surface of Venus': {'ru': 'Поверхность Венеры', 'de': 'Oberfläche der Venus', 'ar': 'سطح الزهرة'},
    'Clouds of Venus': {'ru': 'Облака Венеры', 'de': 'Wolken der Venus', 'ar': 'سحب الزهرة'},
    'Earth': {'ru': 'Земля', 'de': 'Erde', 'ar': 'الأرض'},
    'Surface of Earth': {'ru': 'Поверхность Земли', 'de': 'Oberfläche der Erde', 'ar': 'سطح الأرض'},
    'Clouds of Earth': {'ru': 'Облака Земли', 'de': 'Wolken der Erde', 'ar': 'سحب الأرض'},
    'Oceans of Earth': {'ru': 'Океаны Земли', 'de': 'Ozeane der Erde', 'ar': 'محيطات الأرض'},
    'Caribbean Sea': {'ru': 'Карибское море', 'de': 'Karibisches Meer', 'ar': 'البحر الكاريبي'},
    'Moon': {'ru': 'Луна', 'de': 'Mond', 'ar': 'القمر'},
    'Guang Han Gong': {'ru': 'Гуанханьгун', 'ar': 'غوان هان غون'},
    'Mars': {'ru': 'Марс', 'ar': 'المريخ'},
    'Olympus Mons': {'ru': 'Олимп', 'ar': 'جبل أوليمبوس'},
    'Valles Marineris': {'ru': 'Долины Маринер', 'ar': 'وادي مارينر'},
    'Phobos': {'ru': 'Фобос', 'ar': 'فوبوس'},
    'Deimos': {'ru': 'Деймос', 'ar': 'ديموس'},
    # Jovian system
    'Jupiter': {'ru': 'Юпитер', 'ar': 'المشتري'},
    'Great Red Spot': {'ru': 'Большое красное пятно', 'de': 'Großer Roter Fleck', 'ar': 'البقعة الحمراء العظيمة'},
    'D/Shoemaker–Levy 9 impact site': {'ru': 'След от столкновения Шумейкеров—Леви 9', 'de': 'D/Shoemaker–Levy 9-Einschlagmal', 'ar': 'موقع اصطدام د/شوميكر-ليفي 9'},
    'Wesley impact scar': {'ru': 'След от столкновения Уэсли', 'de': 'Wesley-Einschlagmal', 'ar': 'ندبة اصطدام ويسلي'},
    'Aurorae of Jupiter': {'ru': 'Полярные сияния Юпитера', 'de': 'Jupiterauroren', 'ar': 'شفق المشتري'},
    'Rings of Jupiter': {'ru': 'Кольца Юпитера', 'de': 'Jupiterringe', 'ar': 'حلقات المشتري'},
    'Main ring': {'ru': 'Главное кольцо', 'de': 'Hauptring', 'ar': 'الحلقة الرئيسية'},
    'Amalthea': {'ru': 'Амальтея', 'ar': 'أمالثيا'},
    'Thebe': {'ru': 'Фива', 'ar': 'ثيبي'},
    'Io': {'ru': 'Ио', 'ar': 'آيو'},
    'Europa': {'ru': 'Европа', 'ar': 'أوروبا'},
    'Ganymede': {'ru': 'Ганимед', 'de': 'Ganymed', 'ar': 'غانيميد'},
    'Callisto': {'ru': 'Каллисто', 'de': 'Kallisto', 'ar': 'كاليستو'},
    'Aurorae of Io': {'ru': 'Полярные сияния Ио', 'de': 'Ioauroren', 'ar': 'شفق آيو'},
    'Aurorae of Europa': {'ru': 'Полярные сияния Европы', 'de': 'Europaauroren', 'ar': 'شفق أوروبا'},
    'Aurorae of Ganymede': {'ru': 'Полярные сияния Ганимеда', 'de': 'Ganymedauroren', 'ar': 'شفق غانيميد'},
    'Aurorae of Callisto': {'ru': 'Полярные сияния Каллисто', 'de': 'Kallistoauroren', 'ar': 'شفق كاليستو'},
    # Jovian irregulars
    'Himalia': {'ru': 'Гималия', 'ar': 'هملايا'},
    'Elara': {'ru': 'Элара', 'ar': 'إيلارا'},
    'Pasiphae': {'ru': 'Пасифе', 'ar': 'باسيفي'},
    'Sinope': {'ru': 'Синопе', 'ar': 'سينوبي'},
    'Lysithea': {'ru': 'Лиситея', 'ar': 'ليسيثيا'},
    'Carme': {'ru': 'Карме', 'ar': 'كارم'},
    'Ananke': {'ru': 'Ананке', 'ar': 'أنانك'},
    'Leda': {'ru': 'Леда', 'ar': 'ليدا'},
    'Callirrhoe': {'ru': 'Каллирое', 'ar': 'كاليرهوي'},
    'Themisto': {'ru': 'Фемисто', 'ar': 'ثيميستو'},
    'Megaclite': {'ru': 'Мегаклите', 'ar': 'ميجاكلايت'},
    'Taygete': {'ru': 'Тайгете', 'ar': 'تايجيتي'},
    'Chaldene': {'ru': 'Халдене', 'ar': 'تشالدين'},
    'Harpalyke': {'ru': 'Гарпалике', 'ar': 'هاربليك'},
    'Kalyke': {'ru': 'Калике', 'ar': 'كاليك'},
    'Iocaste': {'ru': 'Иокасте', 'ar': 'إيوكاست'},
    'Erinome': {'ru': 'Эриноме', 'ar': 'إرينوم'},
    'Isonoe': {'ru': 'Исоное', 'ar': 'آيسونوي'},
    'Praxidike': {'ru': 'Праксидике', 'ar': 'براكسيديك'},
    'Autonoe': {'ru': 'Автоное', 'ar': 'أوتوني'},
    'Thyone': {'ru': 'Тионе', 'ar': 'ثيون'},
    'Hermippe': {'ru': 'Гермиппе', 'ar': 'هيرميب'},
    'Eukelade': {'ru': 'Эвкеладе', 'ar': 'إيوكيلاد'},
    'Cyllene': {'ru': 'Киллене', 'ar': 'سيليني'},
    # Saturnian system
    'Saturn': {'ru': 'Сатурн', 'ar': 'زحل'},
    'Aurorae of Saturn': {'ru': 'Полярные сияния Сатурна', 'de': 'Saturnauroren', 'ar': 'شفق زحل'},
    'Rings of Saturn': {'ru': 'Кольца Сатурна', 'de': 'Saturnringe', 'ar': 'حلقات زحل'},
    'D ring': {'ru': 'Кольцо D', 'de': 'D-Ring', 'ar': 'حلقة د'},
    'D72 ringlet': {'ru': 'Кольцо D72', 'de': 'D72-Ring', 'ar': 'حلقة د72'},
    'D73 ringlet': {'ru': 'Кольцо D73', 'de': 'D73-Ring', 'ar': 'حلقة د73'},
    'C ring': {'ru': 'Кольцо C', 'de': 'C-Ring', 'ar': 'حلقة ج'},
    'B ring': {'ru': 'Кольцо B', 'de': 'B-Ring', 'ar': 'حلقة ب'},
    'Cassini Division': {'ru': 'Деление Кассини', 'de': 'Cassinische Teilung', 'ar': 'فجوة كاسيني'},
    'A ring': {'ru': 'Кольцо A', 'de': 'A-Ring', 'ar': 'حلقة أ'},
    'F ring': {'ru': 'Кольцо F', 'de': 'F-Ring', 'ar': 'حلقة و'},
    'G ring': {'ru': 'Кольцо G', 'de': 'G-Ring', 'ar': 'حلقة ز'},
    'E ring': {'ru': 'Кольцо E', 'de': 'E-Ring', 'ar': 'حلقة ه'},
    'Pan': {'ru': 'Пан', 'ar': 'بان'},
    'Daphnis': {'ru': 'Дафнис', 'ar': 'دافنيس'},
    'Atlas': {'ru': 'Атлас', 'ar': 'أطلس'},
    'Prometheus': {'ru': 'Прометей', 'ar': 'برومثيوس'},
    'Pandora': {'ru': 'Пандора', 'ar': 'باندورا'},
    'Janus': {'ru': 'Янус', 'ar': 'يانوس'},
    'Epimetheus': {'ru': 'Эпиметей', 'ar': 'إبيميثيوس'},
    'Aegaeon': {'ru': 'Эгеон', 'ar': 'أيجيون'},
    'Mimas': {'ru': 'Мимас', 'ar': 'ميماس'},
    'Methone': {'ru': 'Мефона', 'ar': 'ميثون'},
    'Pallene': {'ru': 'Паллена', 'ar': 'باليني'},
    'Enceladus': {'ru': 'Энцелад', 'ar': 'إنسيلادوس'},
    'Tethys': {'ru': 'Тефия', 'ar': 'تثيس'},
    'Telesto': {'ru': 'Телесто', 'ar': 'تيلستو'},
    'Calypso': {'ru': 'Калипсо', 'ar': 'كالبيسو'},
    'Dione': {'ru': 'Диона', 'ar': 'ديون'},
    'Helene': {'ru': 'Елена', 'ar': 'هيلين'},
    'Polydeuces': {'ru': 'Полидевк', 'ar': 'بوليدوسيس'},
    'Rhea': {'ru': 'Рея', 'ar': 'ريا'},
    'Titan': {'ru': 'Титан', 'ar': 'تيتان'},
    'Surface of Titan': {'ru': 'Поверхность Титана', 'de': 'Oberfläche von Titan', 'ar': 'سطح تيتان'},
    'Shangri-La': {'ru': 'Шангри-Ла', 'ar': 'شانغري-لا'},
    'Hyperion': {'ru': 'Гиперион', 'ar': 'هايبيريون'},
    'Iapetus': {'ru': 'Япет', 'ar': 'إيابيتوس'},
    # Saturnian irregulars
    'Phoebe': {'ru': 'Феба', 'ar': 'فوبي'},
    'Ymir': {'ru': 'Имир', 'ar': 'يمير'},
    'Paaliaq': {'ru': 'Палиак', 'ar': 'بالياق'},
    'Tarvos': {'ru': 'Тарвос', 'ar': 'تارفوس'},
    'Ijiraq': {'ru': 'Иджирак', 'ar': 'إيجيراق'},
    'Suttungr': {'ru': 'Суттунг', 'ar': 'سوتونغر'},
    'Kiviuq': {'ru': 'Кивиок', 'ar': 'كيفيوك'},
    'Mundilfari': {'ru': 'Мундильфари', 'ar': 'مونديلفاري'},
    'Albiorix': {'ru': 'Альбиорикс', 'ar': 'البيوريكس'},
    'Skathi': {'ru': 'Скади', 'ar': 'سكاثي'},
    'Erriapus': {'ru': 'Эррипо', 'ar': 'إريابوس'},
    'Siarnaq': {'ru': 'Сиарнак', 'ar': 'سيارناق'},
    'Thrymr': {'ru': 'Трюм', 'ar': 'ثريمر'},
    'Narvi': {'ru': 'Нарви', 'ar': 'نارفي'},
    'Aegir': {'ru': 'Эгир', 'ar': 'آيجر'},
    'Bebhionn': {'ru': 'Бефинд', 'ar': 'بيهيون'},
    'Bergelmir': {'ru': 'Бергельмир', 'ar': 'برغيلمير'},
    'Bestla': {'ru': 'Бестла', 'ar': 'بيستلا'},
    'Fornjot': {'ru': 'Форньот', 'ar': 'فورنجوت'},
    'Hyrrokkin': {'ru': 'Гирроккин', 'ar': 'هيروكين'},
    'Kari': {'ru': 'Кари', 'ar': 'كاري'},
    'Tarqeq': {'ru': 'Таркек', 'ar': 'طرقيق'},
    # Uranian system
    'Uranus': {'ru': 'Уран', 'ar': 'أورانوس'},
    'Rings of Uranus': {'ru': 'Кольца Урана', 'de': 'Uranusringe', 'ar': 'حلقات أورانوس'},
    'α and β rings': {'ru': 'Кольца α и β', 'de': 'α- und β-Ringe', 'ar': 'حلقتا α و β'},
    'α ring': {'ru': 'Кольцо α', 'de': 'α-Ring', 'ar': 'حلقة α'},
    'β ring': {'ru': 'Кольцо β', 'de': 'β-Ring', 'ar': 'حلقة β'},
    'η, γ, and δ rings': {'ru': 'Кольца η, γ и δ', 'de': 'η-, γ- und δ-Ringe', 'ar': 'حلقات η، γ، و δ'},
    'η ring': {'ru': 'Кольцо η', 'de': 'η-Ring', 'ar': 'حلقة η'},
    'γ ring': {'ru': 'Кольцо γ', 'de': 'γ-Ring', 'ar': 'حلقة γ'},
    'δ ring': {'ru': 'Кольцо δ', 'de': 'δ-Ring', 'ar': 'حلقة δ'},
    'ε ring': {'ru': 'Кольцо ε', 'de': 'ε-Ring', 'ar': 'حلقة ε'},
    'ν ring': {'ru': 'Кольцо ν', 'de': 'ν-Ring', 'ar': 'حلقة ν'},
    'μ ring': {'ru': 'Кольцо μ', 'de': 'μ-Ring', 'ar': 'حلقة μ'},
    'Portia': {'ru': 'Порция', 'ar': 'بورتيا'},
    'Portia group': {'ru': 'Группа Порции', 'de': 'Portia-Gruppe', 'ar': 'مجموعة بورتيا'},
    'Puck': {'ru': 'Пак', 'ar': 'بوك'},
    'Miranda': {'ru': 'Миранда', 'ar': 'ميراندا'},
    'Ariel': {'ru': 'Ариэль', 'ar': 'أرييل'},
    'Umbriel': {'ru': 'Умбриэль', 'ar': 'أومبريل'},
    'Titania': {'ru': 'Титания', 'ar': 'تيتانيا'},
    'Oberon': {'ru': 'Оберон', 'ar': 'أوبيرون'},
    # Uranian irregulars
    'Caliban': {'ru': 'Калибан', 'ar': 'كاليبان'},
    'Sycorax': {'ru': 'Сикоракса', 'ar': 'سيكوراكس'},
    'Prospero': {'ru': 'Просперо', 'ar': 'بروسبيرو'},
    'Setebos': {'ru': 'Сетебос', 'ar': 'سيتيبوس'},
    'Stephano': {'ru': 'Стефано', 'ar': 'ستفانو'},
    'Trinculo': {'ru': 'Тринкуло', 'ar': 'ترينكولو'},
    # Neptunian system
    'Neptune': {'ru': 'Нептун', 'de': 'Neptun', 'ar': 'نبتون'},
    'Northern Dark Spot': {'ru': 'Северное тёмное пятно', 'de': 'Nördlicher Dunkler Fleck', 'ar': 'البقعة المظلمة الشمالية'},
    'Naiad': {'ru': 'Наяда', 'ar': 'ناياد'},
    'Thalassa': {'ru': 'Таласса', 'ar': 'ثالاسا'},
    'Despina': {'ru': 'Деспина', 'ar': 'دسبينا'},
    'Galatea': {'ru': 'Галатея', 'ar': 'غالاتيا'},
    'Larissa': {'ru': 'Ларисса', 'ar': 'لاريسا'},
    'Proteus': {'ru': 'Протей', 'ar': 'بروتيوس'},
    'Neptunian inner satellites': {'ru': 'Внутренние спутники Нептуна', 'de': 'Innere Satelliten des Neptun', 'ar': 'أقمار نبتون الداخلية'},
    'Triton': {'ru': 'Тритон', 'ar': 'ترايتون'},
    'Nereid': {'ru': 'Нереида', 'ar': 'نيريد'},
    # Neptunian irregulars
    'Halimede': {'ru': 'Галимеда', 'ar': 'هاليميد'},
    'Neso': {'ru': 'Несо', 'ar': 'نيسو'},
    # Minor bodies
    'Ceres': {'ru': 'Церера', 'ar': 'سيريس'},
    'Ahuna Mons': {'ru': 'Горы Ахуна', 'ar': 'جبل أهونا'},
    'Cerealia Facula': {'ru': 'Факула Цереалий', 'ar': 'بقعة سيريس الساطعة'},
    'Haulani Crater': {'ru': 'Кратер Хаулани', 'ar': 'فوهة هولاني'},
    'Vinalia Faculae': {'ru': 'Факулы Виналий', 'ar': 'بقعة فيناليا الساطعة'},
    'Yalode Crater': {'ru': 'Кратер Ялоде', 'ar': 'فوهة يالود'},
    'Pallas': {'ru': 'Паллада', 'ar': 'بالاس'},
    'Juno': {'ru': 'Юнона', 'ar': 'يونو'},
    'Vesta': {'ru': 'Веста', 'ar': 'فيستا'},
    'Iris': {'ru': 'Ирида', 'ar': 'إيريس'},
    'Metis': {'ru': 'Метида', 'ar': 'ميتيس'},
    'Hygiea': {'ru': 'Гигея', 'ar': 'هيجيا'},
    'Egeria': {'ru': 'Эгерия', 'ar': 'إيجيريا'},
    'Eunomia': {'ru': 'Эвномия', 'ar': 'إيونوميا'},
    'Psyche': {'ru': 'Психея', 'ar': 'سايكي'},
    'Fortuna': {'ru': 'Фортуна', 'ar': 'فورتونا'},
    'Lutetia': {'ru': 'Лютеция', 'ar': 'لوتيتا'},
    'Kalliope': {'ru': 'Каллиопа', 'ar': 'كاليوبي'},
    'Themis': {'ru': 'Фемида', 'ar': 'ثيميس'},
    'Amphitrite': {'ru': 'Амфитрита', 'ar': 'أمفيتريت'},
    'Euphrosyne': {'ru': 'Евфросина', 'ar': 'إيوفروسين'},
    'Daphne': {'ru': 'Дафна', 'ar': 'دافني'},
    'Eugenia': {'ru': 'Евгения', 'ar': 'إيوجنيا'},
    'Petit-Prince': {'ru': 'Маленький принц', 'ar': 'الأمير الصغير'},
    'Doris': {'ru': 'Дорида', 'ar': 'دوريس'},
    # 50
    #'Europa': {'ru': 'Европа', 'ar': 'أوروبا'}, # duplicate
    'Cybele': {'ru': 'Кибела', 'ar': 'سيبيلي'},
    'Sylvia': {'ru': 'Сильвия', 'ar': 'سيلفيا'},
    'Romulus': {'ru': 'Ромул', 'ar': 'رومولوس'},
    'Remus': {'ru': 'Рем', 'ar': 'ريموس'},
    'Thisbe': {'ru': 'Фисба', 'ar': 'ثيسبي'},
    'Antiope': {'ru': 'Антиопа', 'ar': 'أنتيوبي'},
    'Minerva': {'ru': 'Минерва', 'ar': 'مينرفا'},
    'Aegis': {'ru': 'Эгида', 'ar': 'أيجيس'},
    'Aurora': {'ru': 'Аврора', 'ar': 'أورورا'},
    # 100
    'Camilla': {'ru': 'Камилла', 'ar': 'كاميلا'},
    'Hermione': {'ru': 'Гермиона', 'ar': 'هريمون'},
    'Elektra': {'ru': 'Электра', 'ar': 'إليكترا'},
    'Pompeja': {'ru': 'Помпея', 'ar': 'بومبيجا'},
    'Kleopatra': {'ru': 'Клеопатра', 'ar': 'كليوباترا'},
    'Ida': {'ru': 'Ида', 'ar': 'إيدا'},
    'Dactyl': {'ru': 'Дактиль', 'ar': 'داكتل'},
    'Mathilde': {'ru': 'Матильда', 'ar': 'ماثيلد'},
    'Justitia': {'ru': 'Юстиция', 'ar': 'يوستيتيا'},
    'Eros': {'ru': 'Эрос', 'ar': 'إروس'},
    'Patientia': {'ru': 'Пациенция', 'ar': 'باتينتيا'},
    'Griseldis': {'ru': 'Гризельда', 'ar': 'غريسلديس'},
    # 500
    'Davida': {'ru': 'Давида', 'ar': 'دافيدا'},
    'Achilles': {'ru': 'Ахиллес', 'ar': 'أخيل'},
    'Scheila': {'ru': 'Шейла', 'ar': 'شيليا'},
    'Patroclus-Menoetius': {'ru': 'Патрокл-Менетий', 'ar': 'باتروكلوس-منويتيوس'},
    'Chimaera': {'ru': 'Химера', 'ar': 'خيميرا'},
    'Hektor': {'ru': 'Гектор', 'ar': 'هكتور'},
    'Nestor': {'ru': 'Нестор', 'ar': 'نستور'},
    'Interamnia': {'ru': 'Интерамния', 'ar': 'إنترامنيا'},
    'Ani': {'ru': 'Ани', 'ar': 'آني'},
    'Priamus': {'ru': 'Приам', 'ar': 'برياموس'},
    'Agamemnon': {'ru': 'Агамемнон', 'ar': 'أغاميمنون'},
    'Hidalgo': {'ru': 'Идальго', 'ar': 'هيدالغو'},
    'Gaspra': {'ru': 'Гаспра', 'ar': 'غاسبرا'},
    # 1000
    'Ganymed': {'ru': 'Ганимед', 'ar': 'غانيميد'},
    'Odysseus': {'ru': 'Одиссей', 'ar': 'أوديسيوس'},
    'Äneas': {'ru': 'Эней', 'ar': 'أيني'},
    'Anchises': {'ru': 'Анхис', 'ar': 'أنخيسيس'},
    'Troilus': {'ru': 'Троил', 'ar': 'ترويلوس'},
    'Celestia': {'ru': 'Селестия', 'ar': 'سيلستيا'},
    'Ajax': {'ru': 'Аякс', 'ar': 'أياكس'},
    'Diomedes': {'ru': 'Диомед', 'ar': 'ديوميديس'},
    'Antilochus': {'ru': 'Антилох', 'ar': 'أنتيلوخوس'},
    'Geographos': {'ru': 'Географ', 'ar': 'جيوغرافوس'},
    'Menelaus': {'ru': 'Менелай', 'ar': 'مينيلاوس'},
    'Telamon': {'ru': 'Теламон', 'ar': 'تيلامون'},
    'Deiphobus': {'ru': 'Деифоб', 'ar': 'ديفوبوس'},
    'Glaukos': {'ru': 'Главк', 'ar': 'غلاوكوس'},
    'Astyanax': {'ru': 'Астианакт', 'ar': 'أستياناكس'},
    'Helenos': {'ru': 'Гелен', 'ar': 'هيلينوس'},
    'Agenor': {'ru': 'Агенор', 'ar': 'أجينور'},
    'Chiron': {'ru': 'Хирон', 'ar': 'خايرون'},
    'Bacchus': {'ru': 'Бахус', 'ar': 'باخوس'},
    'Antenor': {'ru': 'Антенор', 'ar': 'أنتينور'},
    'Hephaistos': {'ru': 'Гефест', 'ar': 'هيفيستوس'},
    'Sarpedon': {'ru': 'Сарпедон', 'ar': 'ساربيدون'},
    'Phereclos': {'ru': 'Ферекл', 'ar': 'فيريكلوس'},
    'Masursky': {'ru': 'Мазурский', 'ar': 'ماسورسكي'},
    'Šteins': {'ru': 'Штейнс', 'ar': 'شتينس'},
    'Phaethon': {'ru': 'Фаэтон', 'ar': 'فايثون'},
    'Paris': {'ru': 'Парис', 'ar': 'باريس'},
    'Mentor': {'ru': 'Ментор', 'ar': 'مينتور'},
    'Eurybates': {'ru': 'Эврибат', 'ar': 'أوريباتيس'},
    'Don Quixote': {'ru': 'Дон Кихот', 'ar': 'دون كيخوتي'},
    'Thestor': {'ru': 'Тестор', 'ar': 'ثيستور'},
    'Toutatis': {'ru': 'Таутатис', 'ar': 'توتاتيس'},
    'Ennomos': {'ru': 'Энном', 'ar': 'إينوموس'},
    'Castalia': {'ru': 'Касталия', 'ar': 'كاستاليا'},
    'Sergestus': {'ru': 'Сергест', 'ar': 'سيرجستوس'},
    'Munroe': {'ru': 'Манро', 'ar': 'مونرو'},
    # 5000
    'Ilioneus': {'ru': 'Илионей', 'ar': 'إيلونيسوس'},
    'Pholus': {'ru': 'Фол', 'ar': 'فولوس'},
    'Cloanthus': {'ru': 'Клоант', 'ar': 'كلوانثوس'},
    'Annefrank': {'ru': 'Аннафранк', 'ar': 'أنيفرانك'},
    'Gault': {'ru': 'Голт', 'ar': 'جولت'},
    'Golevka': {'ru': 'Голевка', 'ar': 'جوليفكا'},
    'Leitus': {'ru': 'Лейтус', 'ar': 'ليتوس'},
    'Tithonus': {'ru': 'Титон', 'ar': 'تيثونوس'},
    'Nessus': {'ru': 'Несс', 'ar': 'نيسوس'},
    'Hypsenor': {'ru': 'Гипсенор', 'ar': 'هيبسينور'},
    'Asbolus': {'ru': 'Асбол', 'ar': 'أسبولوس'},
    'Othryoneus': {'ru': 'Офрионей', 'ar': 'أوثريونيوس'},
    'Erichthonios': {'ru': 'Эрихтоний', 'ar': 'أريخثونوس'},
    'Eurymachos': {'ru': 'Эвримах', 'ar': 'أوريماخوس'},
    'Braille': {'ru': 'Брайль', 'ar': 'بريل'},
    # 10 000
    'Chariklo': {'ru': 'Харикло', 'ar': 'شاريكلو'},
    'Rings of Chariklo': {'ru': 'Кольца Харикло', 'de': 'Ringe der Chariklo', 'ar': 'حلقات شاريكلو'},
    'Westerwald': {'ru': 'Вестервальд', 'ar': 'وستروالد'},
    'Hylonome': {'ru': 'Хилонома', 'ar': 'هيلونوم'},
    'Leucus': {'ru': 'Левк', 'ar': 'ليوكوس'},
    'Ascanios': {'ru': 'Асканий', 'ar': 'أسكانيوس'},
    'Rockox': {'ru': 'Рококс', 'ar': 'روكوسك'},
    'Antiphos': {'ru': 'Антифос', 'ar': 'أنتيفوس'},
    'Polymele': {'ru': 'Полимела', 'ar': 'بوليميلي'},
    'Hypeirochus': {'ru': 'Гиперох', 'ar': 'هايبيروخوس'},
    'Albion': {'ru': 'Алебион', 'ar': 'ألبيون'},
    'Arawn': {'ru': 'Араун', 'ar': 'أراون'},
    'Pyraechmes': {'ru': 'Пирехм', 'ar': 'بيرايخميس'},
    'Thymbraeus': {'ru': 'Фимбрей', 'ar': 'ثيمبرايس'},
    'Zarex': {'ru': 'Зарекс', 'ar': 'زاركس'},
    'Dardanos': {'ru': 'Дардан', 'ar': 'داردانوس'},
    'Demoleon': {'ru': 'Демолеон', 'ar': 'ديموليون'},
    'Chaos': {'ru': 'Хаос', 'ar': 'كيآس'},
    'Varuna': {'ru': 'Варуна', 'ar': 'فارونا'},
    'Dioretsa': {'ru': 'Диоретса', 'ar': 'ديوريتسا'},
    'Orus': {'ru': 'Орус', 'ar': 'أوروس'},
    'Epicles': {'ru': 'Эпикл', 'ar': 'أبيكليس'},
    'Ousha': {'ru': 'Оуша', 'ar': 'أوشا'}, # not confirmed (reads as o'sha)
    'Dorippe': {'ru': 'Дориппе', 'ar': 'دوريبي'},
    'Thasos': {'ru': 'Тасос', 'ar': 'ثاسوس'},
    'Belova': {'ru': 'Белова', 'ar': 'بيلوفا'},
    'Itokawa': {'ru': 'Итокава', 'ar': 'إيتوكاوا'},
    'Binns': {'ru': 'Биннс', 'ar': 'بينس'},
    'Ixion': {'ru': 'Иксион', 'ar': 'إكسيون'},
    'Hippokoon': {'ru': 'Гиппокоон', 'ar': 'هيبوكون'},
    'Elatus': {'ru': 'Элат', 'ar': 'إلاتوس'},
    'Thereus': {'ru': 'Терей', 'ar': 'ثيريوس'},
    'Scottmanley': {'ru': 'Скоттмэнли', 'ar': 'سكوتمانلي'},
    'Rhadamanthus': {'ru': 'Радамант', 'ar': 'رادامانثوس'},
    'Huya': {'ru': 'Гуйя', 'ar': 'هويا'},
    'Kipkeino': {'ru': 'Кипкейно', 'ar': 'كيبكينو'},
    'Typhon': {'ru': 'Тифон', 'ar': 'طيفون'},
    'Echidna': {'ru': 'Ехидна', 'ar': 'أخيدنا'},
    'Lempo–Hiisi': {'ru': 'Лемпо–Хийси', 'ar': 'لمبو-هييسي'},
    'Pelion': {'ru': 'Пелион', 'ar': 'بيليون'},
    # 50 000
    'Quaoar': {'ru': 'Квавар', 'ar': 'كواور'},
    'Donaldjohanson': {'ru': 'Дональдджохансон', 'ar': 'دونالدجانسون'},
    'Okyrhoe': {'ru': 'Окироя', 'ar': 'أوكيرو'},
    'Cyllarus': {'ru': 'Киллар', 'ar': 'كيلاروس'},
    'Deucalion': {'ru': 'Девкалион', 'ar': 'ديوكاليون'},
    'Bienor': {'ru': 'Биенор', 'ar': 'بينور'},
    'Aya': {'ru': 'Айа', 'ar': 'أيا'},
    'Amycus': {'ru': 'Амик', 'ar': 'أميكوس'},
    'Uni': {'ru': 'Уни', 'ar': 'أوني'}, # has moon Tinia (Тиния, تينيا)
    'Logos': {'ru': 'Логос', 'ar': 'لوغوس'},
    'Moza': {'ru': 'Моза', 'ar': 'موزا'}, # not confirmed
    'Echeclus': {'ru': 'Эхекл', 'ar': 'إنخيكلوس'},
    'Ceto': {'ru': 'Кето', 'ar': 'كيتو'},
    'Phorcys': {'ru': 'Форкий', 'ar': 'فوركيس'},
    'Didymos': {'ru': 'Дидим', 'ar': 'ديديموس'},
    'Moshup': {'ru': 'Мошуп', 'ar': 'موشوب'},
    'Borasisi': {'ru': 'Борасизи', 'ar': 'بوراسيسي'},
    'Pabu': {'ru': 'Пабу', 'ar': 'بابو'},
    'Sila–Nunam': {'ru': 'Сила–Нунам', 'ar': 'سيلا-نونام'},
    'Crantor': {'ru': 'Крантор', 'ar': 'كرانتور'},
    'Teharonhiawako': {'ru': 'Таронхайавагон', 'ar': 'تارونهياواكو'},
    'Sawiskera': {'ru': 'Тавискарон', 'ar': 'ساويسكيرا'},
    'Sedna': {'ru': 'Седна', 'ar': 'سدنا'},
    'Orcus': {'ru': 'Орк', 'ar': 'أوركوس'},
    'Vanth': {'ru': 'Вант', 'ar': 'فانث'},
    'Goibniu': {'ru': 'Гоибниу', 'ar': 'غويبنيو'},
    'Torifune': {'ru': 'Торифуне', 'ar': 'توريفون'},
    'Apophis': {'ru': 'Апофис', 'ar': 'أبوفيس'},
    # 100 000
    'Bennu': {'ru': 'Бенну', 'ar': 'بينو'},
    'Salacia': {'ru': 'Салация', 'ar': 'سالاسيا'},
    'Actaea': {'ru': 'Актея', 'ar': 'أكتايا'},
    'Aphidas': {'ru': 'Афида', 'ar': 'أفيداس'},
    'Pluto': {'ru': 'Плутон', 'ar': 'بلوتو'},
    'Baret Montes': {'ru': 'Горы Барре', 'ar': 'جبال باريت'},
    'Belton Regio': {'ru': 'Область Белтона', 'ar': 'منطقة بيلتون'},
    'Lowell Regio': {'ru': 'Область Лоуэлла', 'ar': 'منطقة لويل'},
    'Sputnik Planitia': {'ru': 'Равнина Спутник', 'ar': 'سهل سبوتنيك'},
    'Viking Terra': {'ru': 'Земля Викинг', 'ar': 'أرض فايكنغ'},
    'Charon': {'ru': 'Харон', 'ar': 'شارون'},
    'Neverland Regio': {'ru': 'Область Неверленд', 'ar': 'منطقة نيفرلاند'}, # Mordor Macula
    'Nix': {'ru': 'Никта', 'ar': 'نيكس'},
    'Gleti Crater': {'ru': 'Кратер Глети', 'ar': 'فوهة غليتي'},
    'Hydra': {'ru': 'Гидра', 'ar': 'هيدرا'},
    'Haumea': {'ru': 'Хаумеа', 'ar': 'هوميا'},
    'Dark Red Spot': {'ru': 'Тёмное красное пятно', 'de': 'Dunkelroter Fleck', 'ar': 'البقعة الحمراء المظلمة'},
    'Ring of Haumea': {'ru': 'Кольцо Хаумеа', 'de': 'Ring der Haumea', 'ar': 'حلقة هوميا'},
    'Hiʻiaka': {'ru': 'Хииака', 'ar': 'هياكا'},
    'Namaka': {'ru': 'Намака', 'ar': 'ناماكا'},
    'Eris': {'ru': 'Эрида', 'ar': 'إريس'},
    'Makemake': {'ru': 'Макемаке', 'ar': 'ماكيماكي'},
    'Rumina': {'ru': 'Румина', 'ar': 'رومينا'},
    'Ritona': {'ru': 'Ритона', 'ar': 'ريتونا'},
    'Altjira': {'ru': 'Алтьира', 'ar': 'ألتيرا'},
    'Dinkinesh': {'ru': 'Динкинеш', 'ar': 'دينكنيش'},
    'Ryugu': {'ru': 'Рюгу', 'ar': 'ريوغو'},
    'Cardea': {'ru': 'Кардея', 'ar': 'كارديا'},
    'Varda': {'ru': 'Варда', 'ar': 'فاردا'},
    'Ilmarë': {'ru': 'Ильмарэ', 'ar': 'إلمير'},
    'Achlys': {'ru': 'Ахлис', 'ar': 'أخلس'},
    'Gonggong': {'ru': 'Гунгун', 'ar': 'غونغون'},
    'Xiangliu': {'ru': 'Сянлю', 'ar': 'شيانليو'},
    'Gǃkúnǁʼhòmdímà': {'ru': 'Гкъкунлъ’хомдима', 'ar': 'غونهومديما'},
    'Gǃòʼé ǃHú': {'ru': 'Гкъо’э Къху', 'ar': 'غؤيهو'},
    'Máni': {'ru': 'Мани', 'ar': 'ماني'},
    'Mors–Somnus': {'ru': 'Мор–Сомн', 'ar': 'مورس-سومنوس'},
    'Mors': {'ru': 'Мор', 'ar': 'مورس'},
    'Somnus': {'ru': 'Сомн', 'ar': 'سومنوس'},
    'Rhiphonos': {'ru': 'Рифон', 'ar': 'ريفون'}, # no official ru translation
    'Manwë': {'ru': 'Манвэ', 'ar': 'مانوي'},
    'Thorondor': {'ru': 'Торондор', 'ar': 'ثوروندور'},
    'Otrera': {'ru': 'Отрера', 'ar': 'أوتريرا'},
    'Clete': {'ru': 'Клета', 'ar': 'كليتي'},
    'Eurytus': {'ru': 'Евритион', 'ar': 'أوريتوس'},
    'Kamoʻoalewa': {'ru': 'Камоалева', 'ar': 'كاموأواليوا'},
    'ǂKá̦gára': {'ru': 'Кагара', 'ar': 'كاجارا'}, # no official ru translation
    'Dziewanna': {'ru': 'Девана', 'ar': 'دزيوانا'},
    'Alicanto': {'ru': 'Аликанто', 'ar': 'أليكانتو'},
    # 500 000
    'Arrokoth': {'ru': 'Аррокот', 'ar': 'أروكوث'},
    'Wenu Lobus': {'ru': 'Доля Уэну', 'ar': 'فص وينو'},
    'Weeyo Lobus': {'ru': 'Доля Уээйо', 'ar': 'فص ويوو'},
    'Akasa Collum': {'ru': 'Шея Акаса', 'ar': 'عنق أكاسا'},
    'Zoozve': {'ru': 'Зоозве', 'ar': 'زوزفي'},
    'Chiminigagua': {'ru': 'Чиминигагуа', 'ar': 'شيمينيغاغوا'},
    '’Ayló’chaxnim': {'ru': 'Айло́тчахним', 'ar': 'آيلوتشاخنيم'}, # no official ru translation
    # Comets and interstellar objects
    'ʻOumuamua': {'ru': 'Оумуамуа', 'ar': 'أومواموا'},
    # Comet discovery sites
    'CINEOS': {},
    'NEAT': {},
    'PanSTARRS': {},
    'LONEOS': {},
    'LINEAR': {},
    'WISE': {},
    'Spacewatch': {},
    'Palomar': {},
    'Lemmon': {},
    'Tenagra': {'ru': 'Тенагра', 'ar': 'تيناغرا'},
    'La Sagra': {'ru': 'Ла-Сагра', 'ar': 'لا ساجرا'},
    'Catalina': {'ru': 'Каталина', 'ar': 'كاتالينا'},
    'Siding Spring': {'ru': 'Сайдинг Спринг', 'ar': 'سايدينغ سبرنغ'},
    # Comet discoverers
    'Arend': {'ru': 'Арена', 'ar': 'أريند'},
    'Arend–Rigaux': {'ru': 'Арена — Риго', 'ar': 'أريند-ريجو'},
    'd’Arrest': {'ru': 'д’Арре', 'ar': 'د أريست'},
    'Ashbrook–Jackson': {'ru': 'Ашбрука — Джексона', 'ar': 'أشبروك-جاكسون'},
    'Bernardinelli–Bernstein': {'ru': 'Бернардинелли — Бернштейна', 'ar': 'برناردينيلي-برنستين'},
    'Boattini': {'ru': 'Боаттини', 'ar': 'بوتيني'},
    'Borrelly': {'ru': 'Борелли', 'ar': 'بوريلي'}, # in ru with one "r"
    'Borisov': {'ru': 'Борисова', 'ar': 'بوريسوف'},
    'Churyumov–Gerasimenko': {'ru': 'Чурюмова — Герасименко', 'de': 'Tschurjumow-Gerassimenko', 'ar': 'تشوريوموف-جيراسيمنكو'},
    'Elst–Pizarro': {'ru': 'Эльст — Писарро', 'ar': 'إلست-بيزارو'},
    'Encke': {'ru': 'Энке', 'ar': 'إنكي'},
    'Faye': {'ru': 'Фая', 'ar': 'فاي'},
    'Forbes': {'ru': 'Форбса', 'ar': 'فوربيس'},
    'Garradd': {'ru': 'Гаррадда', 'ar': 'جاراد'},
    'Giacobini–Zinner': {'ru': 'Джакобини — Циннера', 'ar': 'جياكوبيني-زينر'},
    'Gibbs': {'ru': 'Гиббса', 'ar': 'جيبس'},
    'Gleason': {'ru': 'Глисона', 'ar': 'غليسون'},
    'Hale–Bopp': {'ru': 'Хейла — Боппа', 'ar': 'هيل-بووب'},
    'Halley': {'ru': 'Галлея', 'ar': 'هالي'},
    'Hartley': {'ru': 'Хартли', 'ar': 'هارتلي'},
    'Hill': {'ru': 'Хилла', 'ar': 'هيل'},
    'Holmes': {'ru': 'Холмса', 'ar': 'هولمس'},
    'Honda–Mrkos–Pajdušáková': {'ru': 'Хонда — Мркоса — Пайдушаковой', 'ar': 'هوندا-مركوس-بايدوشاكوفا'},
    'Kearns–Kwee': {'ru': 'Кирнса — Гуи', 'ar': 'كيرنسا-كوي'},
    'Kopff': {'ru': 'Копффа', 'ar': 'كوبف'},
    'Kowalski': {'ru': 'Ковальски', 'ar': 'كوالسكي'},
    'Kowal': {'ru': 'Коваля', 'ar': 'كوال'},
    'Kowal–Mrkos': {'ru': 'Коваля — Мркоса', 'ar': 'كوال-مركوس'},
    'Larsen': {'ru': 'Ларсена', 'ar': 'لارسين'},
    'Leonard': {'ru': 'Леонарда', 'ar': 'ليونارد'},
    'Lovejoy': {'ru': 'Лавджоя', 'ar': 'لوفجوي'},
    'Machholz': {'ru': 'Макхольца', 'ar': 'ماكهولز'},
    'McNaught': {'ru': 'Макнота', 'ar': 'ماكنوت'},
    'Neujmin': {'ru': 'Неуймина', 'ar': 'نويمين'},
    'Oterma': {'ru': 'Отерма', 'ar': 'أوتيرما'},
    'Pons–Brooks': {'ru': 'Понса — Брукса', 'ar': 'بونس-بوركس'},
    'Pons–Winnecke': {'ru': 'Понса — Виннеке', 'ar': 'بونس-وينيكي'},
    'Read': {'ru': 'Рида', 'ar': 'ريد'},
    'Russell': {'ru': 'Рассела', 'ar': 'راسل'},
    'Sanguin': {'ru': 'Сангина', 'ar': 'سانغوين'},
    'Schuster': {'ru': 'Шустера', 'ar': 'شوستر'},
    'Schwartz': {'ru': 'Шварца', 'ar': 'شوارتز'},
    'Schwassmann–Wachmann': {'ru': 'Швассмана — Вахмана', 'ar': 'شفاسمان-واخمان'},
    'Shoemaker–Holt': {'ru': 'Шумейкеров — Хольта', 'ar': 'شوميكر-هولت'},
    'Shoemaker–Levy': {'ru': 'Шумейкеров — Леви', 'ar': 'شوميكر-ليفي'},
    'Skiff': {'ru': 'Скиффа', 'ar': 'سكيف'},
    'Tempel': {'ru': 'Темпеля', 'ar': 'تيمبل'},
    'Tempel–Tuttle': {'ru': 'Темпеля — Туттля', 'ar': 'تيمبل-توتل'},
    'Tsuchinshan–ATLAS': {'ru': 'Цзыцзиньшань — ATLAS', 'ar': 'تسوتشينشان-أطلس'},
    'Tuttle': {'ru': 'Туттля', 'ar': 'توتل'},
    'Whipple': {'ru': 'Уиппла', 'ar': 'ويبل'},
    'Wild': {'ru': 'Вильда', 'ar': 'وايلد'},
    'Wilson–Harrington': {'ru': 'Вильсон — Харрингтон', 'ar': 'ويلسون-هارنيغتون'},
    'Wirtanen': {'ru': 'Виртанена', 'ar': 'ويرتانين'},
    'Wiseman–Skiff': {'ru': 'Уайзмана — Скиффа', 'ar': 'وايزمان-سكيف'},
    'Wolf': {'ru': 'Вольфа', 'ar': 'وولف'},
    # Classes
    'Class': {'ru': 'Класс', 'de': 'Klasse', 'ar': 'تصنيف'},
    'Spectral type': {'ru': 'Спектральный класс', 'de': 'Spektraltyp', 'ar': 'النوع الطيفي'},
    'A-type': {'ru': 'Класс A', 'de': 'A-Klasse', 'ar': 'تصنيف A'},
    'B-type': {'ru': 'Класс B', 'de': 'B-Klasse', 'ar': 'تصنيف B'},
    'C-type': {'ru': 'Класс C', 'de': 'C-Klasse', 'ar': 'تصنيف C'},
    'Cb-type': {'ru': 'Класс Cb', 'de': 'Cb-Klasse', 'ar': 'تصنيف Cb'},
    'Cg-type': {'ru': 'Класс Cg', 'de': 'Cg-Klasse', 'ar': 'تصنيف Cg'},
    'Cgh-type': {'ru': 'Класс Cgh', 'de': 'Cgh-Klasse', 'ar': 'تصنيف Cgh'},
    'Ch-type': {'ru': 'Класс Ch', 'de': 'Ch-Klasse', 'ar': 'تصنيف Ch'},
    'D-type': {'ru': 'Класс D', 'de': 'D-Klasse', 'ar': 'تصنيف D'},
    'DP-type': {'ru': 'Класс DP', 'de': 'DP-Klasse', 'ar': 'تصنيف DP'},
    'E-type': {'ru': 'Класс E', 'de': 'E-Klasse', 'ar': 'تصنيف E'},
    'K-type': {'ru': 'Класс K', 'de': 'K-Klasse', 'ar': 'تصنيف K'},
    'L-type': {'ru': 'Класс L', 'de': 'L-Klasse', 'ar': 'تصنيف L'},
    'Ld-type': {'ru': 'Класс Ld', 'de': 'Ld-Klasse', 'ar': 'تصنيف Ld'},
    'M-type': {'ru': 'Класс M', 'de': 'M-Klasse', 'ar': 'تصنيف M'},
    'O-type': {'ru': 'Класс O', 'de': 'O-Klasse', 'ar': 'تصنيف O'},
    'P-type': {'ru': 'Класс P', 'de': 'P-Klasse', 'ar': 'تصنيف P'},
    'PD-type': {'ru': 'Класс PD', 'de': 'PD-Klasse', 'ar': 'تصنيف PD'},
    'Q-type': {'ru': 'Класс Q', 'de': 'Q-Klasse', 'ar': 'تصنيف Q'},
    'R-type': {'ru': 'Класс R', 'de': 'R-Klasse', 'ar': 'تصنيف R'},
    'S-type': {'ru': 'Класс S', 'de': 'S-Klasse', 'ar': 'تصنيف S'},
    'Sa-type': {'ru': 'Класс Sa', 'de': 'Sa-Klasse', 'ar': 'تصنيف Sa'},
    'Sk-type': {'ru': 'Класс Sk', 'de': 'Sk-Klasse', 'ar': 'تصنيف Sk'},
    'Sl-type': {'ru': 'Класс Sl', 'de': 'Sl-Klasse', 'ar': 'تصنيف Sl'},
    'Sq-type': {'ru': 'Класс Sq', 'de': 'Sq-Klasse', 'ar': 'تصنيف Sq'},
    'Sr-type': {'ru': 'Класс Sr', 'de': 'Sr-Klasse', 'ar': 'تصنيف Sr'},
    'Sv-type': {'ru': 'Класс Sv', 'de': 'Sv-Klasse', 'ar': 'تصنيف Sv'},
    'Sw-type': {'ru': 'Класс Sw', 'de': 'Sw-Klasse', 'ar': 'تصنيف Sw'},
    'T-type': {'ru': 'Класс T', 'de': 'T-Klasse', 'ar': 'تصنيف T'},
    'V-type': {'ru': 'Класс V', 'de': 'V-Klasse', 'ar': 'تصنيف V'},
    'Z-type': {'ru': 'Класс Z', 'de': 'Z-Klasse', 'ar': 'تصنيف Z'},
    'X-type': {'ru': 'Класс X', 'de': 'X-Klasse', 'ar': 'تصنيف X'},
    'Xc-type': {'ru': 'Класс Xc', 'de': 'Xc-Klasse', 'ar': 'تصنيف Xc'},
    'Xe-type': {'ru': 'Класс Xe', 'de': 'Xe-Klasse', 'ar': 'تصنيف Xe'},
    'Xk-type': {'ru': 'Класс Xk', 'de': 'Xk-Klasse', 'ar': 'تصنيف Xk'},
    'Xn-type': {'ru': 'Класс Xn', 'de': 'Xn-Klasse', 'ar': 'تصنيف Xn'},
    'Jovian irregulars': {'ru': 'Нерегулярные спутники Юпитера', 'de': 'irreguläre Jupitermonde', 'ar': 'أقمار المشتري غير المنتظمة'},
    'Jupiter trojans': {'ru': 'Троянцы Юпитера', 'de': 'Jupiter-Trojaner', 'ar': 'طروادة المشتري'},
    'Saturnian irregulars': {'ru': 'Нерегулярные спутники Сатурна', 'de': 'irreguläre Saturnmonde', 'ar': 'أقمار زحل غير المنتظمة'},
    'Uranian irregulars': {'ru': 'Нерегулярные спутники Урана', 'de': 'irreguläre Uranusmonde', 'ar': 'أقمار أورانوس غير المنتظمة'},
    'Neptunian irregulars': {'ru': 'Нерегулярные спутники Нептуна', 'de': 'irreguläre Neptunmonde', 'ar': 'أقمار نبتون غير المنتظمة'},
    'Neptune trojans': {'ru': 'Троянцы Нептуна', 'de': 'Neptun-Trojaner', 'ar': 'طروادة نبتون'},
    'Comets': {'ru': 'Кометы', 'de': 'Kometen', 'ar': 'المذنبات'},
    'Damocloids': {'ru': 'Дамоклоиды', 'de': 'Damocloiden', 'ar': 'داموكلويدي'},
    'Centaurs': {'ru': 'Кентавры', 'de': 'Zentauren', 'ar': 'قناطير'},
    'Plutinos': {'ru': 'Плутино', 'de': 'Plutinos', 'ar': 'بلوتينو'},
    'Other resonances': {'ru': 'Другие резонансы', 'de': 'Andere Resonanzen', 'ar': 'رنينات أخرى'},
    'Haumea family': {'ru': 'Семейство Хаумеа', 'de': 'Haumea-Familie', 'ar': 'عائلة هوميا'},
    'Cubewano': {'ru': 'Кьюбивано', 'de': 'Cubewano', 'ar': 'كوبيوانو'},
    'SDO': {'ru': 'Рассеянный диск', 'de': 'SDO', 'ar': 'SDO'},
    'Detached objects': {'ru': 'Обособл. ТНО', 'de': 'Detached Objects', 'ar': 'أجرام منفصلة'},
    # Deep sky objects
    'Quasars': {'ru': 'Квазары', 'de': 'Quasare', 'ar': 'الكوازارات'},
    'Standard AGN': {'ru': 'Стандартное АЯГ', 'de': 'Standard-AGN', 'ar': 'AGN القياسي'},
    'AGN': {'ru': 'АЯГ', 'de': 'AGN', 'ar': 'AGN'},
    'Galaxy bulges': {'ru': 'Балджи галактик', 'de': 'Galaxienbulge', 'ar': 'حوصلات المجرات'},
    'Elliptical galaxies': {'ru': 'Эллиптические галактики', 'de': 'Elliptische Galaxien', 'ar': 'مجرات إهليلجية'},
    'Spiral galaxies': {'ru': 'Спиральные галактики', 'de': 'Spiralgalaxien', 'ar': 'مجرات حلزونية'},
    'Irregular galaxies': {'ru': 'Неправильные галактики', 'de': 'Irreguläre Galaxien', 'ar': 'مجرات غير منتظمة'},
    'Starburst galaxies with': {'ru': 'Галактики со вспышкой зв. образ.', 'de': 'Sternburstgalaxien mit', 'ar': 'مجرات انفجار نجمي مع'}, # "with 0.39 < E(B-V) < 0.50" for example
    'Galactic cirri': {'ru': 'Галактические циррусы', 'de': 'Galaktische Cirri', 'ar': 'السمحاق المجري'},
    'Envelope of CW Leonis': {'ru': 'Оболочка CW Льва', 'de': 'Hülle von CW Leonis', 'ar': 'غلاف CW الأسد'},
    'Planetary nebula': {'ru': 'Планетарная туманность', 'de': 'Planetarischer Nebel', 'ar': 'سديم كوكبي'},
    'Nova, nebular phase': {'ru': 'Новая, фаза туманности', 'de': 'Nova, nebulöse Phase', 'ar': 'المستعر، الطور السديمي'},
    # Materials
    'Soil at Venera 13 landing site': {'ru': 'Грунт на месте посадки Венеры-13', 'de': 'Boden am Landeplatz von Venera 13', 'ar': 'تربة في موقع هبوط فينيرا 13'},
    'Rocks at Venera 13 landing site': {'ru': 'Камни на месте посадки Венеры-13', 'de': 'Felsen am Landeplatz von Venera 13', 'ar': 'صخور في موقع هبوط فينيرا 13'},
    'Bright red drift at Pathfinder landing site': {'ru': 'Ярко-красный нанос на м. посадки Pathfinder', 'de': 'Hellroter Drift am Pathfinder-Landeplatz', 'ar': 'انجراف أحمر ساطع في موقع هبوط باثفايندر'},
    'Bright rock at Pathfinder landing site': {'ru': 'Яркий камень на месте посадки Pathfinder', 'de': 'Heller Fels am Pathfinder-Landeplatz', 'ar': 'صخرة ساطعة في موقع هبوط باثفايندر'},
    'Dark rock at Pathfinder landing site': {'ru': 'Тёмный камень на м. посадки Pathfinder', 'de': 'Dunkler Fels am Pathfinder-Landeplatz', 'ar': 'صخرة داكنة في موقع هبوط باثفايندر'},
    'Pink rock at Pathfinder landing site': {'ru': 'Розовый камень на м. посадки Pathfinder', 'de': 'Rosa Fels am Pathfinder-Landeplatz', 'ar': 'صخرة وردية في موقع هبوط باثفايندر'},
    'Rock at Pathfinder landing site': {'ru': 'Камень на месте посадки Pathfinder', 'de': 'Fels am Pathfinder-Landeplatz', 'ar': 'صخرة في موقع هبوط باثفايندر'},
    'Bright soil at Pathfinder landing site': {'ru': 'Яркий грунт на месте посадки Pathfinder', 'de': 'Heller Boden am Pathfinder-Landeplatz', 'ar': 'تربة ساطعة في موقع هبوط باثفايندر'},
    'Dark soil at Pathfinder landing site': {'ru': 'Тёмный грунт на месте посадки Pathfinder', 'de': 'Dunkler Boden am Pathfinder-Landeplatz', 'ar': 'تربة داكنة في موقع هبوط باثفايندر'},
    'Disturbed soil at Pathfinder landing site': {'ru': 'След на грунте от Pathfinder', 'de': 'Gestörter Boden am Pathfinder-Landeplatz', 'ar': 'تربة مضطربة في موقع هبوط باثفايندر'},
    'Lamb-like soil at Pathfinder landing site': {'ru': 'Смешанный грунт на м. посадки Pathfinder', 'de': 'Gemischter Boden am Pathfinder-Landeplatz', 'ar': 'تربة مختلطة في موقع هبوط باثفايندر'},
    'Soil at Pathfinder landing site': {'ru': 'Грунт на месте посадки Pathfinder', 'de': 'Boden am Pathfinder-Landeplatz', 'ar': 'تربة في موقع هبوط باثفايندر'},
    'Ice at Phoenix landing site': {'ru': 'Лёд на месте посадки Phoenix', 'de': 'Eis am Phoenix-Landeplatz', 'ar': 'جليد في موقع هبوط فينيكس'},
    'Soil at Phoenix landing site': {'ru': 'Грунт на месте посадки Phoenix', 'de': 'Boden am Phoenix-Landeplatz', 'ar': 'تربة في موقع هبوط فينيكس'},
    'Martian dust, 130 nm': {'ru': 'Пыль, 130 нм', 'de': 'Marsstaub, 130 nm', 'ar': 'غبار مريخي، 130 نم'},
    'Martian dust, 165 nm': {'ru': 'Пыль, 165 нм', 'de': 'Marsstaub, 165 nm', 'ar': 'غبار مريخي، 165 نم'},
    'Martian dust, 180 nm': {'ru': 'Пыль, 180 нм', 'de': 'Marsstaub, 180 nm', 'ar': 'غبار مريخي، 180 نم'},
    'Martian snow, 100 μm': {'ru': 'Снег, 100 мкм', 'de': 'Mars-Schnee, 100 μm', 'ar': 'ثلج مريخي، 100 مكم'},
    'Martian snow, 100 μm and 0.01% dust': {'ru': 'Марсианский снег, 100 мкм и 0,01% пыли', 'de': 'Mars-Schnee, 100 μm und 0,01% Staub', 'ar': 'ثلج مريخي، 100 مكم و0,01% غبار'},
    'Martian snow, 100 μm and 0.1% dust': {'ru': 'Марсианский снег, 100 мкм и 0,1% пыли', 'de': 'Mars-Schnee, 100 μm und 0,1% Staub', 'ar': 'ثلج مريخي، 100 مكم و0,1% غبار'},
    'Martian snow, 100 μm and 1% dust': {'ru': 'Марсианский снег, 100 мкм и 1% пыли', 'de': 'Mars-Schnee, 100 μm und 1% Staub', 'ar': 'ثلج مريخي، 100 مكم و1% غبار'},
    'Martian snow, 100 μm and 10% dust': {'ru': 'Марсианский снег, 100 мкм и 10% пыли', 'de': 'Mars-Schnee, 100 μm und 10% Staub', 'ar': 'ثلج مريخي، 100 مكم و10% غبار'},
    'Martian snow, 350 μm': {'ru': 'Марсианский снег, 350 мкм', 'de': 'Mars-Schnee, 350 μm', 'ar': 'ثلج مريخي، 350 مكم'},
    'Martian snow, 350 μm and 0.015% dust': {'ru': 'Марсианский снег, 350 мкм и 0,015% пыли', 'de': 'Mars-Schnee, 350 μm und 0,015% Staub', 'ar': 'ثلج مريخي، 350 مكم و0,015% غبار'},
    'Martian snow, 500 μm': {'ru': 'Марсианский снег, 500 мкм', 'de': 'Mars-Schnee, 500 μm', 'ar': 'ثلج مريخي، 500 مكم'},
    'Martian snow, 500 μm and 0.01% dust': {'ru': 'Марсианский снег, 500 мкм и 0,01% пыли', 'de': 'Mars-Schnee, 500 μm und 0,01% Staub', 'ar': 'ثلج مريخي، 500 مكم و0,01% غبار'},
    'Martian snow, 500 μm and 0.1% dust': {'ru': 'Марсианский снег, 500 мкм и 0,1% пыли', 'de': 'Mars-Schnee, 500 μm und 0,1% Staub', 'ar': 'ثلج مريخي، 500 مكم و0,1% غبار'},
    'Martian snow, 500 μm and 1% dust': {'ru': 'Марсианский снег, 500 мкм и 1% пыли', 'de': 'Mars-Schnee, 500 μm und 1% Staub', 'ar': 'ثلج مريخي، 500 مكم و1% غبار'},
    'Martian snow, 500 μm and 10% dust': {'ru': 'Марсианский снег, 500 мкм и 10% пыли', 'de': 'Mars-Schnee, 500 μm und 10% Staub', 'ar': 'ثلج مريخي، 500 مكم و10% غبار'},
    'Martian firn, 2500 μm': {'ru': 'Марсианский фирн, 2500 мкм', 'de': 'Mars-Firn, 2500 μm', 'ar': 'ثلج حبيبي مريخي، 2500 مكم'},
    'Martian firn, 2500 μm and 0.01% dust': {'ru': 'Марсианский фирн, 2500 мкм и 0,01% пыли', 'de': 'Mars-Firn, 2500 μm und 0,01% Staub', 'ar': 'ثلج حبيبي مريخي، 2500 مكم و0,01% غبار'},
    'Martian firn, 2500 μm and 0.1% dust': {'ru': 'Марсианский фирн, 2500 мкм и 0,1% пыли', 'de': 'Mars-Firn, 2500 μm und 0,1% Staub', 'ar': 'ثلج حبيبي مريخي، 2500 مكم و0,1% غبار'},
    'Martian firn, 2500 μm and 1% dust': {'ru': 'Марсианский фирн, 2500 мкм и 1% пыли', 'de': 'Mars-Firn, 2500 μm und 1% Staub', 'ar': 'ثلج حبيبي مريخي، 2500 مكم و1% غبار'},
    'Martian firn, 2500 μm and 10% dust': {'ru': 'Марсианский фирн, 2500 мкм и 10% пыли', 'de': 'Mars-Firn, 2500 μm und 10% Staub', 'ar': 'ثلج حبيبي مريخي، 2500 مكم و10% غبار'},
    'Martian glacier, 14000 μm': {'ru': 'Марсианский ледник, 14000 мкм', 'de': 'Mars-Gletschereis, 14000 μm', 'ar': 'نهر جليدي مريخي، 14000 مكم'},
    'Martian glacier, 14000 μm and 0.01% dust': {'ru': 'Марсианский ледник 14000 мкм и 0,01% пыли', 'de': 'Mars-Gletschereis, 14000 μm und 0,01% Staub', 'ar': 'نهر جليدي مريخي، 14000 مكم و0,01% غبار'},
    'Martian glacier, 14000 μm and 0.1% dust': {'ru': 'Марсианский ледник, 14000 мкм и 0,1% пыли', 'de': 'Mars-Gletschereis, 14000 μm und 0,1% Staub', 'ar': 'نهر جليدي مريخي، 14000 مكم و0,1% غبار'},
    'Martian glacier, 14000 μm and 1% dust': {'ru': 'Марсианский ледник, 14000 мкм и 1% пыли', 'de': 'Mars-Gletschereis, 14000 μm und 1% Staub', 'ar': 'نهر جليدي مريخي، 14000 مكم و1% غبار'},
    'Martian glacier, 14000 μm and 10% dust': {'ru': 'Марсианский ледник, 14000 мкм и 10% пыли', 'de': 'Mars-Gletschereis, 14000 μm und 10% Staub', 'ar': 'نهر جليدي مريخي، 14000 مكم و10% غبار'},
    'Solid methane': {'ru': 'Твёрдый метан', 'de': 'Festes Methan', 'ar': 'الميثان الصلب'},
    'Liquid methane': {'ru': 'Жидкий метан', 'de': 'Flüssiges Methan', 'ar': 'الميثان السائل'},
    # Skies
    'Sky of Venus': {'ru': 'Небо Венеры', 'de': 'Himmel der Venus', 'ar': 'سماء الزهرة'},
    'Sky of Earth': {'ru': 'Небо Земли', 'de': 'Himmel der Erde', 'ar': 'سماء الأرض'},
    'Sky of Mars': {'ru': 'Небо Марса', 'de': 'Himmel vom Mars', 'ar': 'سماء المريخ'},

    # Other
    'Equal-energy spectrum': {'ru': 'Плоский спектр', 'de': 'Homogenes Energiespektrum', 'ar': 'طيف الطاقة المتساوية'}
}

# Sort in key length descending order to prevent nested word errors
names = dict(sorted(names.items(), key=lambda x: len(x[0]), reverse=True))


# Notes localization
notes = {
    # - General
    'km': {'ru': 'км', 'ar': 'كم'},
    'Spectrum': {'ru': 'Спектр', 'de': 'Spektrum', 'ar': 'الطيف'},
    'Photometry': {'ru': 'Фотометрия', 'de': 'Fotometrie', 'ar': 'القياس الضوئي'},
    'Synthetic spectrum': {'ru': 'Синтетический спектр', 'de': 'Synthetisches Spektrum', 'ar': 'طيف تركيبي'},
    'Composite spectrum': {'ru': 'Композитный спектр', 'de': 'Zusammengesetztes Spektrum', 'ar': 'طيف مركب'},
    'Surface': {'ru': 'Поверхность', 'de': 'Oberfläche', 'ar': 'السطح'},
    'Phase angle': {'ru': 'Фазовый угол', 'de': 'Phasenwinkel', 'ar': 'زاوية الطور'},
    'Maximum': {'ru': 'Максимум', 'ar': 'الحد الأقصى'},
    'Minimum': {'ru': 'Минимум', 'ar': 'الحد الأدنى'},
    'Weighted mean': {'ru': 'Взвешенное среднее', 'de': 'Gewichteter Durchschnitt', 'ar': 'المتوسط الموزون'},
    # - Surface features
    'Red': {'ru': 'Красные', 'de': 'Rote', 'ar': 'أحمر'},
    'White material': {'ru': 'Белый материал', 'de': 'Weißes Material', 'ar': 'مواد بيضاء'},
    'Yellow material': {'ru': 'Жёлтый материал', 'de': 'Gelbes Material', 'ar': 'مواد صفراء'},
    'Red material': {'ru': 'Красный материал', 'de': 'Rotes Material', 'ar': 'مواد حمراء'},
    'Less-red': {'ru': 'Менее красные', 'de': 'Weniger rote', 'ar': 'أقل حمرة'},
    'Gray': {'ru': 'Серые', 'de': 'Graue', 'ar': 'رمادي'},
    'Bright spots': {'ru': 'Яркие пятна', 'de': 'Helle Flecken', 'ar': 'بقع ساطعة'},
    'Bright areas': {'ru': 'Яркие участки', 'de': 'Helle Regionen', 'ar': 'مناطق ساطعة'},
    'Dark areas': {'ru': 'Тёмные участки', 'de': 'Dunkle Regionen', 'ar': 'مناطق داكنة'},
    'Dark boulder terrain': {'ru': 'Тёмные валуны', 'de': 'Terrain dunkler Felsbrocken', 'ar': 'تضاريس صخرية داكنة'},
    'Red impact crater': {'ru': 'Красный кратер', 'de': 'Roter Einschlagkrater', 'ar': 'فوهة اصطدام حمراء'},
    # 'Red blotch': {'ru': 'Красное пятно', 'de': 'Roter Fleck', 'ar': 'لطخة حمراء'}, # Gleti on Nix
    'Unresolved photometry': {'ru': 'Неразрешённая фотометрия', 'de': 'Unaufgelöste Photometrie', 'ar': 'القياس الضوئي غير المحلول'}, # Dark Red Spot on Haumea
    '25% of maximum cross-section': {'ru': '25% макс. попереч. сечения', 'de': '25% des maximalen Querschnitts', 'ar': '25% من المقطع العرضي الأقصى'},
    'Bright polar cap': {'ru': 'Яркая полярная шапка', 'de': 'Helle Polkappe', 'ar': 'قلنسوة قطبية ساطعة'},
    'Dark polar cap': {'ru': 'Тёмная полярная шапка', 'de': 'Dunkle Polkappe', 'ar': 'قلنسوة قطبية داكنة'},
    'Polar region': {'ru': 'Полярный регион', 'de': 'Polargebiet', 'ar': 'منطقة قطبية'},
    'Equatorial belt': {'ru': 'Экваториальный пояс', 'de': 'Äquatorgürtel', 'ar': 'الحزام الاستوائي'},
    'Anti-solar belt': {'ru': 'Антисолярный пояс', 'de': 'Antisolarer Gürtel', 'ar': 'الحزام المضاد للشمس'},
    'Limb': {'ru': 'Лимб', 'de': 'Rand', 'ar': 'الحافة'},
    'Clouds': {'ru': 'Облака', 'de': 'Wolken', 'ar': 'السحب'},
    'Frost band': {'ru': 'Полоса мерзлоты', 'de': 'Frost-Band', 'ar': 'نطاق صقيع'},
    'Anomalous scattering region': {'ru': 'Регион с аномальным рассеянием', 'de': 'Anomale Streuungsregion', 'ar': 'منطقة تشتت شاذ'},
    # - Surface orientation / spatial sectors
    'Near side': {'ru': 'Видимая сторона', 'de': 'Erdzugewandte Seite', 'ar': 'الجانب القريب'},
    'Far side': {'ru': 'Обратная сторона', 'de': 'Erdabgewandte Seite', 'ar': 'الجانب البعيد'},
    'Leading side': {'ru': 'Ведущая сторона', 'de': 'Führende Seite', 'ar': 'الجانب المتقدم'},
    'Trailing side': {'ru': 'Ведомая сторона', 'de': 'Folgende Seite', 'ar': 'الجانب المتأخر'},
    'Leading hemisphere': {'ru': 'Ведущее полушарие', 'de': 'Führende Hemisphäre', 'ar': 'نصف الكرة المتقدم'},
    'Trailing hemisphere': {'ru': 'Ведомое полушарие', 'de': 'Folgende Hemisphäre', 'ar': 'نصف الكرة المتأخر'},
    'Northwest midplane': {'ru': 'Северно-западная полуплоскость', 'de': 'Nordwestliche Mittelebene', 'ar': 'المستوى الأوسط الشمالي الغربي'},
    'Southeast midplane': {'ru': 'Южно-восточная полуплоскость', 'de': 'Südöstliche Mittelebene', 'ar': 'المستوى الأوسط الجنوبي الشرقي'},
    'Northern part': {'ru': 'Северная часть', 'de': 'Nördlicher Teil', 'ar': 'الجزء الشمالي'},
    'Eastern part': {'ru': 'Восточная часть', 'de': 'Östlicher Teil', 'ar': 'الجزء الشرقي'},
    'West': {'ru': 'к западу', 'de': 'West', 'ar': 'الغرب'},
    'East': {'ru': 'к востоку', 'de': 'Ost', 'ar': 'الشرق'},
    # - Venus
    'Venera 9': {'ru': 'Венера-9', 'ar': 'فينيرا 9'},
    'Venera 10': {'ru': 'Венера-10', 'ar': 'فينيرا 10'},
    'Venera 11': {'ru': 'Венера-11', 'ar': 'فينيرا 11'},
    'Venera 13': {'ru': 'Венера-13', 'ar': 'فينيرا 13'},
    'Venera 14': {'ru': 'Венера-14', 'ar': 'فينيرا 14'},
    # - Earth and Moon
    'Archean': {'ru': 'Архей', 'de': 'Archaikum', 'ar': 'الدهر السحيق'},
    'Proterozoic': {'ru': 'Протерозой', 'de': 'Proterozoikum', 'ar': 'دهر الطلائع'},
    'Deserted land': {'ru': 'Безрастительная земля', 'de': 'Vegetationslose Fläche', 'ar': 'أرض جرداء'},
    'Vegetated land': {'ru': 'Растительный покров', 'de': 'Bewachsene Fläche', 'ar': 'أرض ذات غطاء نباتي'},
    'Highlands': {'ru': 'Материки', 'de': 'Hochland', 'ar': 'المرتفعات'},
    'Maria': {'ru': 'Моря', 'de': 'Maria', 'ar': 'البحار'},
    "Chang'e-3 Landing Site": {'ru': 'Место посадки Чанъэ-3', 'de': "Chang'e-3 Landestelle", 'ar': 'موقع هبوط تشانغ آه-3'},
    # - Jupiter
    'Fragment-E': {'ru': 'Фрагмент-E', 'ar': 'الشظية-E'},
    # - Minor body categories
    'Greek camp': {'ru': 'Греки', 'de': 'Griechisches Lager', 'ar': 'المعسكر اليوناني'},
    'Trojan camp': {'ru': 'Троянцы', 'de': 'Trojanisches Lager', 'ar': 'المعسكر الطروادي'},
    'Jupiter family': {'ru': 'Семейства Юпитера', 'de': 'Jupiter Familie', 'ar': 'عائلة المشتري'},
    'Jupiter family, active': {'ru': 'Семейства Юпитера, активные', 'de': 'Jupiter Familie, aktive', 'ar': 'عائلة المشتري، النشطة'},
    'Short-period': {'ru': 'Короткопериодические', 'de': 'Kurzperiodisch', 'ar': 'قصيرة الدورة'},
    'Long-period': {'ru': 'Долгопериодические', 'de': 'Langperiodisch', 'ar': 'طويلة الدورة'},
    'Long-period, active': {'ru': 'Долгопериодические, активные', 'de': 'Langperiodisch, aktive', 'ar': 'طويلة الدورة، النشطة'},
    'Hot, inner objects': {'ru': 'Тёплые, внутренние объекты', 'de': 'Heiße, innere Objekte', 'ar': 'الأجرام الداخلية، الحارة'},
    'Cold, outer objects': {'ru': 'Холодные, внешние объекты', 'de': 'Kalte, äußere Objekte', 'ar': 'الأجرام الخارجية، الباردة'},
    # - Minor body categories
    'Upper limit albedo': {'ru': 'Верхний предел альбедо', 'de': 'Obergrenze Albedo', 'ar': 'الحد الأقصى للعاكسية'},
    'Near the aphelion': {'ru': 'Вблизи афелия', 'de': 'In der Nähe des Aphels', 'ar': 'قريب من الأوج'},
    'Active': {'ru': 'Активные', 'de': 'Aktive', 'ar': 'نشيط'},
    'Inactive': {'ru': 'Неактивные', 'de': 'Inaktive', 'ar': 'غير نشيط'},
    'Fragment 73P-C': {'ru': 'Фрагмент 73P-C', 'de': 'Fragment 73P-C', 'ar': 'الشظية 73P-C'},
    'Nucleus': {'ru': 'Ядро', 'de': 'Kern', 'ar': 'النواة'},
    'Tail': {'ru': 'Хвост', 'de': 'Schweif', 'ar': 'الذيل'},
    'Coma': {'ru': 'Кома', 'de': 'Koma', 'ar': 'الذؤابة'},
    'Inner coma': {'ru': 'Внутренняя кома', 'de': 'Innere Koma', 'ar': 'الذؤابة الداخلية'},
    'Outer coma': {'ru': 'Внешняя кома', 'de': 'Äußere Koma', 'ar': 'الذؤابة الخارجية'},
    'Extended coma': {'ru': 'Расширенная кома', 'de': 'Erweiterte Koma', 'ar': 'الذؤابة الممتدة'},
    'Coma particles dominated': {'ru': 'Преобладают частицы комы', 'de': 'Koma-Teilchen dominieren', 'ar': 'جسيمات الذؤابة المسيطرة'},
    'Dust ejecta': {'ru': 'Пылевой выброс', 'de': 'Staubexplosionen', 'ar': 'غبار مطرود'},
    'Pre-outburst': {'ru': 'Перед выбросом', 'de': 'Vor dem Ausbruch', 'ar': 'ما قبل الثوران'},
    'Post-outburst': {'ru': 'После выброса', 'de': 'Nach dem Ausbruch', 'ar': 'ما بعد الثوران'},
    # - Surface types
    'Amorphous water ice': {'ru': 'Аморфный водяной лёд', 'de': 'Amorphes Wassereis', 'ar': 'جليد مائي غير متبلور'},
    'Crystallized water ice': {'ru': 'Кристаллизованный водяной лёд', 'de': 'Kristallisiertes Wassereis', 'ar': 'جليد مائي متبلور'},
    'Porous grains model': {'ru': 'Модель полых зёрен', 'de': 'Poröse Körner-Modell', 'ar': 'نموذج الحبيبات المسامية'},
    'Compact grains model': {'ru': 'Модель компактных зёрен', 'de': 'Kompakte Körner-Modell', 'ar': 'نموذج الحبيبات المدمجة'},
    # - Chemicals
    'Pyroxene': {'ru': 'Пироксен', 'ar': 'البيروكسين'},
    'Solid methane': {'ru': 'Твёрдый метан', 'de': 'Festes Methan', 'ar': 'الميثان الصلب'},
    'Liquid methane': {'ru': 'Жидкий метан', 'de': 'Flüssiges Methan', 'ar': 'الميثان السائل'},
    # - Stars
    'With companion': {'ru': 'С компаньоном', 'de': 'Mit Begleiter', 'ar': 'مع مرافق'},
    'With interstellar dust extinction': {'ru': 'С межзвёздным поглощением пылью', 'de': 'Mit Extinktion durch interstellaren Staub', 'ar': 'مع خفوت الغبار البينجمي'},
    'Knot': {'ru': 'Узел', 'de': 'Knoten', 'ar': 'عقدة'},
    'Nitrogen type': {'ru': 'Азотный тип', 'de': 'WN-Typ', 'ar': 'النوع النيتروجيني'},
    'Carbon type': {'ru': 'Углеродный тип', 'de': 'WC-Typ', 'ar': 'النوع الكربوني'},
    # - Deep sky
    'Starting point is SED by Richards et al. 2006': {'ru': 'На основе SED от Richards et al. 2006', 'de': 'Ausgangspunkt ist SED von Richards et al. 2006', 'ar': 'نقطة البداية هي توزيع الطاقة الطيفي (SED) لريتشاردز وآخرين 2006'},
    'Hydrogen emission lines dominating': {'ru': 'Доминирование эмиссионных линий водорода', 'de': 'Wasserstoff-Emissionslinien dominieren', 'ar': 'هيمنة خطوط انبعاث الهيدروجين'},
    'Strong forbidden emission lines': {'ru': 'Сильные запрещённые эмиссионные линии', 'de': 'Starke verbotene Emissionslinien', 'ar': 'خطوط انبعاث ممنوعة قوية'},
    # - Sky
    'Clear': {'ru': 'Ясное', 'de': 'Klarer', 'ar': 'صافية'},
    'Overcast': {'ru': 'Пасмурное', 'de': 'Bewölkter', 'ar': 'غائمة'},
    'Intermediate': {'ru': 'Переменное', 'de': 'Wechselhaftes', 'ar': 'متقلبة'},
    # - Aurorae
    'High aurora': {'ru': 'Высотные сияния', 'de': 'Hohe Aurora', 'ar': 'الشفق المرتفع'},
    'Brightest aurora': {'ru': 'Ярчайшие сияния', 'de': 'Hellste Aurora', 'ar': 'الشفق شديد السطوع'},
    'Deep aurora': {'ru': 'Глубокие сияния', 'de': 'Tiefe Aurora', 'ar': 'الشفق المنخفض'},
    # - Months
    'January': {'ru': 'Январь', 'de': 'Januar', 'ar': 'يناير'},
    'February': {'ru': 'Февраль', 'de': 'Februar', 'ar': 'فبراير'},
    'March': {'ru': 'Март', 'de': 'März', 'ar': 'مارس'},
    'April': {'ru': 'Апрель', 'de': 'April', 'ar': 'أبريل'},
    'May': {'ru': 'Май', 'de': 'Mai', 'ar': 'مايو'},
    'June': {'ru': 'Июнь', 'de': 'Juni', 'ar': 'يونيو'},
    'July': {'ru': 'Июль', 'de': 'Juli', 'ar': 'يوليو'},
    'August': {'ru': 'Август', 'de': 'August', 'ar': 'أغسطس'},
    'September': {'ru': 'Сентябрь', 'de': 'September', 'ar': 'سبتمبر'},
    'October': {'ru': 'Октябрь', 'de': 'Oktober', 'ar': 'أكتوبر'},
    'November': {'ru': 'Ноябрь', 'de': 'November', 'ar': 'نوفمبر'},
    'December': {'ru': 'Декабрь', 'de': 'Dezember', 'ar': 'ديسمبر'},
}

# Sort in key length descending order to prevent nested word errors
notes = dict(sorted(notes.items(), key=lambda x: len(x[0]), reverse=True))
