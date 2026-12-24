# All site text, in Hebrew, English and Spanish. Edit here, then run build.py.
SITE = 'https://kudshastudios.com'
TORAH = 'https://kudshatorah.com'
WA = 'https://wa.me/16468213280'

NAV = [  # id, he, en, es
    ('torah', 'אפליקציית הלימוד', 'Learning app', 'App de estudio'),
    ('films', 'סרטים', 'Films', 'Películas'),
    ('heroes', 'אפליקציית המשחק', 'Game app', 'App de juego'),
    ('games', 'משחקי מחשב', 'PC games', 'Juegos de PC'),
    ('cards', 'קלפים', 'Cards', 'Cartas'),
    ('box', 'משחקי קופסה', 'Board games', 'Juegos de mesa'),
    ('bricks', 'לבני בנייה', 'Bricks', 'Bloques'),
]

UI = {
  'tag': ('סיפורים, לימוד ומשחק, מן המקורות של תורת ישראל', 'Stories, learning and play, from the sources of the Torah', 'Historias, estudio y juego, desde las fuentes de la Torá'),
  'sound': ('▶ לצפייה עם קול', '▶ Watch with sound', '▶ Ver con sonido'),
  'mute': ('השתקה', 'Mute', 'Silenciar'),
  'ours': ('המותגים שלנו', 'Our brands', 'Nuestras marcas'),
  'principle_h': ('הכול מן המקורות', 'Everything from the sources', 'Todo desde las fuentes'),
  'principle': ('כל דמות, מקום, חפץ וסיפור נבנים מתוך פסוקי התנ״ך, דברי חז״ל וההלכה, עם ציון המקור. מה שאין לו מקור, לא נכנס.',
                'Every figure, place, object and story is built from the verses of Tanakh, the words of the Sages and halacha, with its source noted. What has no source does not go in.',
                'Cada figura, lugar, objeto e historia se construye a partir de los versículos del Tanaj, las palabras de los Sabios y la halajá, con su fuente indicada. Lo que no tiene fuente, no entra.'),
  'langs': ('בעברית, באנגלית ובספרדית', 'In Hebrew, English and Spanish', 'En hebreo, inglés y español'),
  'soon': ('בקרוב', 'Coming soon', 'Próximamente'),
  'open': ('לפתוח', 'Open', 'Abrir'),
  'more': ('לפרטים', 'Learn more', 'Más información'),
  'contact': ('צרו קשר בוואטסאפ', 'Contact us on WhatsApp', 'Contáctenos por WhatsApp'),
  'home': ('דף הבית', 'Home', 'Inicio'),
  'rights': ('כל הזכויות שמורות', 'All rights reserved', 'Todos los derechos reservados'),
  'back': ('לכל המותגים', 'All brands', 'Todas las marcas'),
}

# id: (title he/en/es, short he/en/es, long he/en/es, image, cta (url, he,en,es) or None)
BRANDS = {
 'torah': (('אפליקציית קודשא', 'The Kudsha app', 'La app Kudsha'),
   ('אפליקציה ללימוד תורה, בכל יום', 'A Torah learning app, every day', 'Una app para estudiar Torá, cada día'),
   ('סידור מבואר, פרשת השבוע עם המפרשים, חוק לישראל, הלכה יומית, משנה וגמרא בביאור משולב, חסידות, מוסר, הלכה לבית, מסע לימוד אישי ושיעורים לאבא ולבן. הכול בעיצוב אחד, ביום ובלילה, בטלפון ובמחשב.',
    'An explained siddur, the weekly portion with its commentators, Chok LeYisrael, daily halacha, Mishnah and Gemara with a woven explanation, Chassidut, mussar, halacha for the home, a personal learning journey and lessons for father and son. All in one design, by day and by night, on phone and computer.',
    'Un sidur explicado, la parashá semanal con sus comentaristas, Jok LeIsrael, halajá diaria, Mishná y Guemará con explicación entrelazada, jasidut, musar, halajá para el hogar, un viaje de estudio personal y clases para padre e hijo. Todo en un mismo diseño, de día y de noche, en el teléfono y en la computadora.'),
   'torah.jpg', (TORAH, 'כניסה לאפליקציה', 'Open the app', 'Abrir la app')),
 'films': (('סרטים', 'Films', 'Películas'),
   ('סיפורי מעשיות של רבי נחמן מברסלב', 'The tales of Rebbe Nachman of Breslov', 'Los cuentos del Rebe Najman de Breslov'),
   ('שלוש עשרה המעשיות של רבי נחמן מברסלב, כסרטים מצוירים עם קריינות, בעברית, באנגלית ובספרדית. הסרטים נמצאים בתוך אפליקציית קודשא, לצד הטקסט המלא של כל מעשייה.',
    'The thirteen tales of Rebbe Nachman of Breslov as illustrated, narrated films, in Hebrew, English and Spanish. The films are inside the Kudsha app, next to the full text of each tale.',
    'Los trece cuentos del Rebe Najman de Breslov como películas ilustradas y narradas, en hebreo, inglés y español. Las películas están dentro de la app Kudsha, junto al texto completo de cada cuento.'),
   'tales.jpg', (TORAH + '/?a=kd-tales', 'לסרטים באפליקציה', 'Watch in the app', 'Ver en la app')),
 'heroes': (('אפליקציית המשחק', 'The game app', 'La app de juego'),
   ('משחק אפליקציה עם דמויות מן התנ״ך', 'An app game with figures from the Tanakh', 'Un juego de app con figuras del Tanaj'),
   ('משחק לטלפון ולטאבלט שבו הדמויות הן אנשי התנ״ך, מוצגים בענווה וביראת שמיים, כמו שהם מתוארים בפסוקים ובדברי חז״ל. כל משימה נשענת על מקור, וכל מקור מוצג לשחקן.',
    'A phone and tablet game whose figures are the people of the Tanakh, shown with humility and fear of Heaven, as the verses and the Sages describe them. Every mission rests on a source, and every source is shown to the player.',
    'Un juego para teléfono y tableta cuyas figuras son las personas del Tanaj, mostradas con humildad y temor del Cielo, tal como las describen los versículos y los Sabios. Cada misión se apoya en una fuente, y cada fuente se muestra al jugador.'),
   'heroes', None),
 'bricks': (('Kudsha Bricks', 'Kudsha Bricks', 'Kudsha Bricks'),
   ('ערכות בנייה לפי הפסוקים', 'Building sets by the verses', 'Sets de construcción según los versículos'),
   ('ערכות לבני בנייה שנבנות מתוך המידות והפרטים שבפסוקים ובדברי חז״ל, עם חוברת הוראות ומדריך מקורות בכל ערכה, כדי שהבנייה תהיה גם לימוד.',
    'Brick building sets built from the measurements and details in the verses and the words of the Sages, with an instruction booklet and a sources guide in every set, so that building is also learning.',
    'Sets de bloques de construcción hechos a partir de las medidas y los detalles de los versículos y las palabras de los Sabios, con un manual de instrucciones y una guía de fuentes en cada set, para que construir sea también aprender.'),
   'bricks', None),
 'games': (('משחקי מחשב', 'PC Games', 'Juegos de PC'),
   ('חמש מערכות מן התנ״ך', 'Five campaigns from the Tanakh', 'Cinco campañas del Tanaj'),
   ('חמישה משחקי מחשב על אבות האומה ומנהיגיה: אברהם, יעקב, יוסף, משה ודוד. כל שלב נבנה מן הפסוקים ומן המדרשים, והמדרש מסומן כמדרש עם מקורו.',
    'Five PC games about the fathers and leaders of the nation: Avraham, Yaakov, Yosef, Moshe and David. Every level is built from the verses and the Midrash, and Midrash is marked as Midrash with its source.',
    'Cinco juegos de PC sobre los patriarcas y líderes del pueblo: Avraham, Yaakov, Yosef, Moshé y David. Cada nivel se construye a partir de los versículos y el Midrash, y el Midrash se marca como Midrash con su fuente.'),
   'games', None),
 'cards': (('קלפי קודשא', 'Kudsha cards', 'Cartas Kudsha'),
   ('293 קלפים מן התנ״ך ומדברי חז״ל', '293 cards from the Tanakh and the Sages', '293 cartas del Tanaj y de los Sabios'),
   ('סדרת קלפים לאיסוף, למשחק וללימוד: דמויות, ניסיונות וכוחות מן התנ״ך ומדברי חז״ל. אותם קלפים נמצאים גם באפליקציית המשחק.',
    'A card series to collect, play and learn: figures, trials and strengths from the Tanakh and the words of the Sages. The same cards are also in the game app.',
    'Una serie de cartas para coleccionar, jugar y aprender: figuras, pruebas y fuerzas del Tanaj y de las palabras de los Sabios. Las mismas cartas están también en la app de juego.'),
   'cards', None),
 'box': (('משחקי קופסה', 'Board games', 'Juegos de mesa'),
   ('שישה עשר משחקים לשולחן המשפחה', 'Sixteen games for the family table', 'Dieciséis juegos para la mesa familiar'),
   ('נחלה, ימין ושמאל, המסע לארץ, שבע השנים, עשרה ניסיונות ועוד. כל משחק יוצא מן הפסוקים, ובחוברת החוקים יש דף מקורות.',
    'Nachalah, Yamin uSmol, The Journey to the Land, The Seven Years, Ten Trials and more. Every game grows out of the verses, and the rulebook has a sources page.',
    'Najalá, Yamín uSmol, El viaje a la Tierra, Los siete años, Diez pruebas y más. Cada juego nace de los versículos, y el reglamento incluye una página de fuentes.'),
   'box', None),
}

# Home page showcase ("open tabs"): samples of each brand.
SHOW_UI = {
  'screens': ('מבט לתוך האפליקציה', 'A look inside the app', 'Un vistazo a la app'),
  'films_h': ('שלוש עשרה המעשיות', 'The thirteen tales', 'Los trece cuentos'),
  'tale': ('מעשייה', 'Tale', 'Cuento'),
  'in_dev': ('בפיתוח', 'In development', 'En desarrollo'),
  'campaigns': ('המערכות', 'The campaigns', 'Las campañas'),
  'midrash': ('המדרש מסומן כמדרש, עם מקורו.', 'Midrash is marked as Midrash, with its source.', 'El Midrash se marca como Midrash, con su fuente.'),
}
SCREENS = [  # file, caption
  ('home', ('דף הבית', 'Home', 'Inicio')),
  ('siddur', ('הסידור', 'The siddur', 'El sidur')),
  ('parasha', ('פרשת השבוע', 'Weekly portion', 'Parashá semanal')),
  ('bavli', ('תלמוד בבלי', 'Talmud Bavli', 'Talmud Bavli')),
]
TORAH_CHIPS = [
  ('סידור מבואר', 'Explained siddur', 'Sidur explicado'),
  ('פרשת השבוע', 'Weekly portion', 'Parashá semanal'),
  ('חוק לישראל', 'Chok LeYisrael', 'Jok LeIsrael'),
  ('הלכה יומית', 'Daily halacha', 'Halajá diaria'),
  ('משנה', 'Mishnah', 'Mishná'),
  ('תלמוד בבלי', 'Talmud Bavli', 'Talmud Bavli'),
  ('חסידות', 'Chassidut', 'Jasidut'),
  ('מוסר', 'Mussar', 'Musar'),
  ('סיפורי צדיקים', 'Stories of tzaddikim', 'Historias de tzadikim'),
  ('תהילים', 'Tehillim', 'Tehilim'),
]
PILLARS = {
 'cards': [
  (('לאסוף', 'Collect', 'Coleccionar'), ('דמויות, כוחות, ניסיונות וקלפי זהב מיוחדים, בכל תקופות התנ״ך.', 'Figures, strengths, trials and special gold cards, across all the periods of the Tanakh.', 'Figuras, fuerzas, pruebas y cartas de oro especiales, de todas las épocas del Tanaj.')),
  (('לשחק', 'Play', 'Jugar'), ('משחק לשני שחקנים, עם חוברת חוקים ברורה.', 'A game for two players, with a clear rulebook.', 'Un juego para dos jugadores, con un reglamento claro.')),
  (('ללמוד', 'Learn', 'Aprender'), ('להכיר את הסיפור והמידה שמאחורי כל דמות.', 'Get to know the story and the character trait behind every figure.', 'Conocer la historia y la cualidad detrás de cada figura.')),
 ],
 'box': [
  (('נחלה', 'Nachalah', 'Najalá'), ('ההתיישבות בארץ ישראל, על מפה של נחלות השבטים.', 'Settling the Land of Israel, on a map of the tribes’ portions.', 'El asentamiento en la Tierra de Israel, sobre un mapa de las porciones de las tribus.')),
  (('ימין ושמאל', 'Yamin uSmol', 'Yamín uSmol'), ('אברהם ולוט נפרדים בדרך, ״אם השמאל ואימנה״ (בראשית יג, ט).', 'Avraham and Lot part ways: “if to the left, I will go right” (Bereshit 13:9).', 'Avraham y Lot se separan: «si a la izquierda, yo iré a la derecha» (Bereshit 13:9).')),
  (('דבר יום ביומו', 'Dvar Yom beYomo', 'Dvar Yom beYomó'), ('לקט המן במדבר, יום אחר יום (שמות טז, ד).', 'Gathering the manna in the desert, day by day (Shemot 16:4).', 'La recolección del maná en el desierto, día a día (Shemot 16:4).')),
 ],
 'heroes': [
  (('דמויות מן התנ״ך', 'Figures from the Tanakh', 'Figuras del Tanaj'),
   ('מוצגות בענווה וביראת שמיים, כמו שהן מתוארות בפסוקים ובדברי חז״ל.', 'Shown with humility and fear of Heaven, as the verses and the Sages describe them.', 'Mostradas con humildad y temor del Cielo, como las describen los versículos y los Sabios.')),
  (('לכל משימה מקור', 'A source for every mission', 'Una fuente para cada misión'),
   ('כל משימה נשענת על פסוק או על דברי חז״ל, והמקור מוצג לשחקן.', 'Every mission rests on a verse or on the words of the Sages, and the source is shown to the player.', 'Cada misión se apoya en un versículo o en las palabras de los Sabios, y la fuente se muestra al jugador.')),
  (('לכל המשפחה', 'For the whole family', 'Para toda la familia'),
   ('בטלפון ובטאבלט, בעברית, באנגלית ובספרדית.', 'On phone and tablet, in Hebrew, English and Spanish.', 'En teléfono y tableta, en hebreo, inglés y español.')),
 ],
 'bricks': [
  (('מידות לפי המקורות', 'Measurements from the sources', 'Medidas según las fuentes'),
   ('המידות נלקחות מן הפסוקים ומדברי חז״ל, בקנה מידה אחד וקבוע.', 'Measurements are taken from the verses and the Sages, at one fixed scale.', 'Las medidas se toman de los versículos y de los Sabios, a una escala única y fija.')),
  (('חוברת הוראות', 'Instruction booklet', 'Manual de instrucciones'),
   ('בנייה שלב אחר שלב, ברורה לילדים ולהורים.', 'Step-by-step building, clear for children and parents.', 'Construcción paso a paso, clara para niños y padres.')),
  (('מדריך מקורות', 'Sources guide', 'Guía de fuentes'),
   ('בכל ערכה מדריך שמסביר מאיזה פסוק ומאיזה מדרש בא כל פרט.', 'Every set has a guide explaining which verse and which Midrash each detail comes from.', 'Cada set trae una guía que explica de qué versículo y de qué Midrash viene cada detalle.')),
 ],
}
CAMPAIGNS = [  # Hebrew initial, name, scope
  ('א', ('אברהם אבינו', 'Avraham', 'Avraham'), ('בראשית יב–כה', 'Bereshit 12–25', 'Bereshit 12–25')),
  ('י', ('יעקב אבינו', 'Yaakov', 'Yaakov'), ('בראשית כה–נ', 'Bereshit 25–50', 'Bereshit 25–50')),
  ('י', ('יוסף הצדיק', 'Yosef', 'Yosef'), ('בראשית לז–נ', 'Bereshit 37–50', 'Bereshit 37–50')),
  ('מ', ('משה רבנו', 'Moshe', 'Moshé'), ('שמות ב – דברים לד', 'Shemot 2 – Devarim 34', 'Shemot 2 – Devarim 34')),
  ('ד', ('דוד המלך', 'King David', 'El rey David'), ('שמואל א טז – מלכים א ב', 'I Shmuel 16 – I Melachim 2', 'I Shmuel 16 – I Melajim 2')),
]
SERIES_SOON = [
  ('אגדתא', 'Agadeta', 'Agadeta'),
  ('תא חזי', 'Ta Chazi', 'Ta Jazí'),
  ('הירושלמי', 'HaYerushalmi', 'HaYerushalmi'),
]
SHOW_UI['series'] = ('סדרות חדשות', 'New series', 'Nuevas series')
SHOW_UI['series_soon'] = ('סדרה חדשה · בקרוב', 'New series · Coming soon', 'Nueva serie · Próximamente')


# ---- December 2026 redesign ----
HERO = {
  'h': (('אבא, מה זה', '״מורשה״?'), ('Abba, what does', 'morasha mean?'), ('Abba, ¿qué significa', 'morashá?')),
  'sub': ('כל מילה מהתורה, וההסבר בדיוק במקום.', 'Every word of the Torah, with its explanation right in place.', 'Cada palabra de la Torá, con su explicación en el lugar exacto.'),
  'see': ('איך זה נראה', 'See how it looks', 'Ver cómo se ve'),
}
WEAVE = {
  'h': ('הפסוק נשאר כמו שהוא. ההסבר נכנס בין המילים.', 'The verse stays as it is. The explanation goes between the words.', 'El versículo queda como es. La explicación entra entre las palabras.'),
  'on': ('עם ביאור', 'With explanation', 'Con explicación'),
  'off': ('הפסוק בלבד', 'Verse only', 'Solo el versículo'),
  'src': ('דברים לג, ד', 'Devarim 33:4', 'Devarim 33:4'),
  # (kind, text): v = verse, b = explanation. As shown in the app.
  'he': [('v', 'תּוֹרָה צִוָּה־לָנוּ מֹשֶׁה'), ('b', 'התורה שציווה לנו משה'), ('v', 'מוֹרָשָׁה קְהִלַּת יַעֲקֹב:'), ('b', 'היא ירושה לכל קהילת יעקב; אחזנו בה, ולא נעזוב אותה.')],
  'en': [('v', 'Moshe commanded us the Torah, an inheritance of the congregation of Yaakov.'), ('b', 'The Torah is the inheritance of all the congregation of Yaakov; we hold on to it and will never leave it.')],
  'es': [('v', 'Moshé nos ordenó una Torá, herencia de la congregación de Yaakov.'), ('b', 'La Torá es la herencia de todo el pueblo; nos aferramos a ella y nunca la dejaremos.')],
}
TODAY_H = ('מה פותחים היום', 'What to open today', 'Qué abrir hoy')
TODAY = [  # screen, moment, what, text
  ('chok', ('כל יום', 'Every day', 'Cada día'), ('חוק לישראל מבואר', 'Chok LeYisrael, explained', 'Jok LeIsrael, explicado'),
   ('תורה, נביאים, כתובים, משנה, גמרא, זוהר, הלכה ומוסר ליום הזה, עם ביאור פשוט.', 'Torah, Prophets, Writings, Mishnah, Gemara, Zohar, halacha and mussar for this day, with a plain explanation.', 'Torá, Profetas, Escritos, Mishná, Guemará, Zóhar, halajá y musar para este día, con una explicación sencilla.')),
  ('siddur', ('לפני התפילה', 'Before prayer', 'Antes de rezar'), ('הסידור המבואר', 'The explained siddur', 'El sidur explicado'),
   ('קטע אחר קטע, עם ההלכה, הטעם והדרכה מעשית.', 'Passage by passage, with the halacha, the meaning and practical guidance.', 'Pasaje por pasaje, con la halajá, el sentido y una guía práctica.')),
  ('parasha', ('לקראת שבת', 'Toward Shabbat', 'Hacia Shabat'), ('פרשת השבוע', 'The weekly parasha', 'La parashá semanal'),
   ('שניים מקרא ואחד תרגום, המפרשים, ורעיונות לשולחן שבת.', 'The parasha twice with Targum Onkelos, the commentators, and ideas for the Shabbat table.', 'La parashá dos veces con Targum Onkelos, los comentaristas e ideas para la mesa de Shabat.')),
  ('bavli', ('בחברותא', 'With a study partner', 'Con un compañero'), ('תלמוד בבלי', 'Talmud Bavli', 'Talmud Bavli'),
   ('כל מסכתות הש״ס, דף אחר דף. סדר מועד וסדר נשים כבר בביאור משולב.', 'Every tractate of the Talmud, page by page. Seder Moed and Seder Nashim already have the woven explanation.', 'Todos los tratados del Talmud, página por página. Seder Moed y Seder Nashim ya tienen la explicación entrelazada.')),
  ('game', ('כשיש כמה דקות', 'With a few minutes', 'Con unos minutos'), ('מסע הלימוד', 'The Learning Journey', 'El viaje de estudio'),
   ('עונים מה המטרה, ומקבלים מסלול אישי של שיעורים קצרים ותרגול.', 'Say what your goal is, and get a personal path of short lessons and practice.', 'Diga cuál es su objetivo y reciba un camino personal de clases breves y práctica.')),
  ('quick', ('כשיש שאלה', 'When a question comes up', 'Cuando surge una pregunta'), ('הלכות מהירות', 'Quick Halacha', 'Halajá rápida'),
   ('תשובות קצרות לשאלות הנפוצות ביותר, עם המקורות.', 'Short answers to the most common questions, with the sources.', 'Respuestas breves a las preguntas más frecuentes, con las fuentes.')),
  ('banim', ('עם הילדים', 'With the children', 'Con los niños'), ('והגדת לבנך', 'Tell Your Child', 'Le contarás a tu hijo'),
   ('שיעורים קצרים לאבא ולבן, לפי הגיל: סיפור, מקור, לקח ומעשה.', 'Short lessons for a father and son, by age: a story, a source, a lesson and something to do.', 'Clases breves para padre e hijo, según la edad: un relato, una fuente, una enseñanza y una acción.')),
]
ALSO = ('ויש גם הלכה יומית, משנה, חסידות, מוסר, תהילים וסיפורי צדיקים.', 'There is also daily halacha, Mishnah, Chassidut, mussar, Tehillim and stories of tzaddikim.', 'También hay halajá diaria, Mishná, jasidut, musar, Tehilim e historias de tzadikim.')
WHO_H = ('למי זה', 'Who it is for', 'Para quién es')
WHO = [
  ('abba', ('להורה שהילד שלו שואל, והוא רוצה לענות.', 'For the parent whose child asks, and who wants to answer.', 'Para el padre cuyo hijo pregunta, y que quiere responder.')),
  ('saba', ('לסבא ולנכד, כל אחד בשפה שלו.', 'For a grandfather and grandson, each in his own language.', 'Para un abuelo y su nieto, cada uno en su idioma.')),
  ('chavruta', ('למי שלומד שנים, ולמי שהתחיל השבוע.', 'For those who have learned for years, and those who began this week.', 'Para quien estudia desde hace años, y para quien empezó esta semana.')),
]
FILM_H = ('חצי דקה על האפליקציה', 'Half a minute about the app', 'Medio minuto sobre la app')
PLAY = ('לצפייה בסרט', 'Play the film', 'Ver la película')
TALES_H = ('סיפורי מעשיות, שלושה עשר סרטים', 'Sippurei Maasiyot, thirteen films', 'Sippurei Maasiyot, trece películas')
STUDIO_H = ('ועוד מהסטודיו', 'More from the studio', 'Más del estudio')
CLOSE = ('מה שאין לו מקור, לא נכנס.', 'What has no source does not go in.', 'Lo que no tiene fuente, no entra.')
CLOSE_P = ('כל דמות, מקום, חפץ וסיפור נבנים מתוך פסוקי התנ״ך, דברי חז״ל וההלכה, עם ציון המקור.', 'Every figure, place, object and story is built from the verses of Tanakh, the words of the Sages and halacha, with its source noted.', 'Cada figura, lugar, objeto e historia se construye a partir de los versículos del Tanaj, las palabras de los Sabios y la halajá, con su fuente indicada.')
OPEN = ('כניסה לאפליקציה', 'Open the app', 'Abrir la app')
SKIP = ('דילוג לתוכן', 'Skip to content', 'Saltar al contenido')

# ---- cinematic home (24 Dec, second direction) ----
CINE = {
  'h': (('זו התורה שלנו.', 'בידיים שלכם.'), ('This is our Torah.', 'In your hands.'), ('Esta es nuestra Torá.', 'En sus manos.')),
  'sub': ('סיפורים, לימוד ומשחק, מן המקורות של תורת ישראל', 'Stories, learning and play, from the sources of the Torah', 'Historias, estudio y juego, desde las fuentes de la Torá'),
  'app': ('פתאום מבינים.', 'Suddenly, it makes sense.', 'De pronto, se entiende.'),
  'tales': ('סיפורי מעשיות', 'Sippurei Maasiyot', 'Sippurei Maasiyot'),
  'tales_p': ('שלוש עשרה המעשיות של רבי נחמן מברסלב, בסרטים, עם הביאור.', 'The thirteen tales of Rebbe Nachman of Breslov, on film, with the explanation.', 'Los trece cuentos del Rebe Najman de Breslov, en película, con la explicación.'),
  'game': ('אוספים, לומדים, משחקים.', 'Collect, learn, play.', 'Coleccionar, aprender, jugar.'),
  'game_p': ('אפליקציית המשחק, עם דמויות מן התנ״ך ומקור לכל משימה.', 'The game app, with figures from the Tanakh and a source for every mission.', 'La app de juego, con figuras del Tanaj y una fuente para cada misión.'),
  'pc_p': ('משחקי מחשב. חמש מערכות מן התנ״ך: אברהם, יעקב, יוסף, משה ודוד.', 'PC games. Five campaigns from the Tanakh: Avraham, Yaakov, Yosef, Moshe and David.', 'Juegos de PC. Cinco campañas del Tanaj: Avraham, Yaakov, Yosef, Moshé y David.'),
  'pc': ('להיכנס לתוך הסיפור.', 'Step inside the story.', 'Entrar en la historia.'),
}

CINE.update({
  'cards': ('לאסוף. להכיר. ללמוד.', 'Collect. Discover. Learn.', 'Coleccionar. Conocer. Aprender.'),
  'cards_p': ('קלפי קודשא. 293 קלפים מן התנ״ך ומדברי חז״ל.', 'Kudsha cards. 293 cards from the Tanakh and the words of the Sages.', 'Cartas Kudsha. 293 cartas del Tanaj y de las palabras de los Sabios.'),
  'box': ('כל המשפחה סביב השולחן.', 'The family around the table.', 'La familia en la mesa.'),
  'box_p': ('שישה עשר משחקי קופסה שיוצאים מן הפסוקים.', 'Sixteen board games that grow out of the verses.', 'Dieciséis juegos de mesa que nacen de los versículos.'),
  'bricks': ('לבנות את הפסוק.', 'Build the verse.', 'Construir el versículo.'),
  'bricks_p': ('Kudsha Bricks. ערכות לבני בנייה לפי המידות והפרטים שבפסוקים.', 'Kudsha Bricks. Building sets by the measurements and details in the verses.', 'Kudsha Bricks. Sets de construcción según las medidas y los detalles de los versículos.'),
})
GALLERY = {'cards': ['cards1', 'cards2'], 'box': ['box1', 'box2', 'box3'], 'bricks': ['bricks1', 'bricks2', 'bricks3']}


# ---- 24 Dec 2026 update: the app as it is now, the three new film series ----
CINE.update({
  'rooms': ('בית שלם של לימוד.', 'A whole house of learning.', 'Toda una casa de estudio.'),
  'rooms_p': ('כל דלת נפתחת למדור אחר. לוחצים, ונכנסים.', 'Every door opens to another section. Tap, and walk in.', 'Cada puerta abre otra sección. Toque y entre.'),
  'day': ('ביום ובלילה.', 'By day, by night.', 'De día y de noche.'),
  'day_p': ('האפליקציה מוארת ביום ורגועה בלילה, לפי שעות הזריחה והשקיעה. ואפשר גם לבחור לבד.', 'The app is bright by day and calm by night, following sunrise and sunset. You can also choose for yourself.', 'La app es luminosa de día y serena de noche, según la salida y la puesta del sol. También puede elegir usted.'),
  'series': ('שלוש סדרות חדשות.', 'Three new series.', 'Tres series nuevas.'),
  'series_p': ('סיפורי חז״ל והזוהר, בסרטים עם קריינות בעברית, באנגלית ובספרדית.', 'Stories of the Sages and the Zohar, on film, narrated in Hebrew, English and Spanish.', 'Relatos de los Sabios y del Zóhar, en película, narrados en hebreo, inglés y español.'),
})
SERIES = [  # picture, name (SERIES_SOON), source
  ('agadta', ('מן התלמוד הבבלי', 'From the Talmud Bavli', 'Del Talmud Bavli')),
  ('tachazi', ('מספר הזוהר', 'From the Zohar', 'Del Zóhar')),
  ('yerushalmi', ('מן התלמוד הירושלמי', 'From the Talmud Yerushalmi', 'Del Talmud Yerushalmi')),
]
ROOMS = [  # picture, app section key, name, line. The first eight are also on the home page.
  ('game', 'G19ZBLcTYMmTgjQ4sBX9k4', ('מסע הלימוד', 'The Learning Journey', 'El viaje de estudio'), ('מסלול אישי, צעד אחר צעד', 'A personal path, step by step', 'Un camino personal, paso a paso')),
  ('basis', 'kd-basis', ('הלכות בסיס', 'Halacha Basics', 'Halajá básica'), ('לומדים הלכה, חדר אחר חדר', 'Learning halacha, room by room', 'Halajá, habitación por habitación')),
  ('banim', 'kd-banim', ('והגדת לבנך', 'Tell Your Child', 'Le contarás a tu hijo'), ('שיעורים קצרים לאבא ולבן', 'Short lessons for father and son', 'Clases breves para padre e hijo')),
  ('quick', 'kd-quick', ('הלכות מהירות', 'Quick Halacha', 'Halajá rápida'), ('שאלה, תשובה קצרה ומקור', 'A question, a short answer, a source', 'Pregunta, respuesta breve y fuente')),
  ('bircat', '32KN12diHyNQx6uXwn1GyM', ('ברכת המזון', 'Birkat HaMazon', 'Birkat Hamazón'), ('עם התוספות לפי היום', 'With the additions for the day', 'Con los añadidos del día')),
  ('gedolim', 'kd-gedolim', ('גדולי הדורות', 'Giants of the Generations', 'Los grandes de las generaciones'), ('מי היה, ובאיזה סדר ללמוד', 'Who he was, and where to begin', 'Quién fue y por dónde empezar')),
  ('nashim', 'kd-nashim', ('לבת ישראל', 'For Women', 'Para mujeres'), ('לימוד קצר לכל יום', 'A short study for each day', 'Un estudio breve para cada día')),
  ('tehillim', 'kd-tehillim', ('תהילים', 'Tehillim', 'Tehilim'), ('עם פירוש רש״י', 'With Rashi’s commentary', 'Con el comentario de Rashi')),
  ('halacha', 'S17qyvJT8cQAY68eSVSf7D', ('הלכות מבוארות', 'Explained Halacha', 'Halajá explicada'), ('שולחן ערוך ונושאי כליו', 'Shulchan Aruch and its commentators', 'Shulján Aruj y sus comentaristas')),
  ('mishnah', 'MKXZD5QzvLTXJ57FK6BEJr', ('משנה', 'Mishnah', 'Mishná'), ('שישה סדרי משנה', 'The six orders of the Mishnah', 'Los seis órdenes de la Mishná')),
  ('ancient', 'G9TrNYBqTDBxJiRYMCJnrB', ('ספרים עתיקים', 'Ancient Books', 'Libros antiguos'), ('ספר יצירה, הבהיר והקנה', 'Sefer Yetzirah, Bahir and Kanah', 'Séfer Yetzirá, Bahir y Kaná')),
  ('shiurim', 'kd-shiurim', ('שיעורים לשמיעה', 'Lessons to Listen', 'Clases para escuchar'), ('לשמוע תורה בדרך', 'Hear Torah on the way', 'Escuchar Torá en el camino')),
]
