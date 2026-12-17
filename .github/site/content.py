# All site text, in Hebrew, English and Spanish. Edit here, then run build.py.
SITE = 'https://kudshastudios.com'
TORAH = 'https://kudshatorah.com'
WA = 'https://wa.me/16468213280'

NAV = [  # id, he, en, es
    ('torah', 'קודשא תורה', 'Kudsha Torah', 'Kudsha Torá'),
    ('films', 'סרטים', 'Films', 'Películas'),
    ('heroes', 'Kudsha Heroes', 'Kudsha Heroes', 'Kudsha Heroes'),
    ('bricks', 'Kudsha Bricks', 'Kudsha Bricks', 'Kudsha Bricks'),
    ('games', 'משחקי מחשב', 'PC Games', 'Juegos de PC'),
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
 'torah': (('קודשא תורה', 'Kudsha Torah', 'Kudsha Torá'),
   ('אפליקציה ללימוד תורה, בכל יום', 'A Torah learning app, every day', 'Una app para estudiar Torá, cada día'),
   ('סידור מבואר, פרשת השבוע עם המפרשים, חוק לישראל, הלכה יומית, משנה וגמרא בביאור משולב, חסידות, מוסר, סיפורי צדיקים וכלים לבית היהודי. הכול בעיצוב אחד, ופועל גם בטלפון וגם במחשב.',
    'An explained siddur, the weekly portion with its commentators, Chok LeYisrael, daily halacha, Mishnah and Gemara with a woven explanation, Chassidut, mussar, stories of tzaddikim and tools for the Jewish home. All in one design, on phone and computer.',
    'Un sidur explicado, la parashá semanal con sus comentaristas, Jok LeIsrael, halajá diaria, Mishná y Guemará con explicación entrelazada, jasidut, musar, historias de tzadikim y herramientas para el hogar judío. Todo en un mismo diseño, en el teléfono y en la computadora.'),
   'torah.jpg', (TORAH, 'כניסה לאפליקציה', 'Open the app', 'Abrir la app')),
 'films': (('סרטים', 'Films', 'Películas'),
   ('סיפורי מעשיות של רבי נחמן מברסלב', 'The tales of Rebbe Nachman of Breslov', 'Los cuentos del Rebe Najman de Breslov'),
   ('שלוש עשרה המעשיות של רבי נחמן מברסלב, כסרטים מצוירים עם קריינות, בעברית, באנגלית ובספרדית. הסרטים נמצאים בתוך אפליקציית קודשא, לצד הטקסט המלא של כל מעשייה.',
    'The thirteen tales of Rebbe Nachman of Breslov as illustrated, narrated films, in Hebrew, English and Spanish. The films are inside the Kudsha app, next to the full text of each tale.',
    'Los trece cuentos del Rebe Najman de Breslov como películas ilustradas y narradas, en hebreo, inglés y español. Las películas están dentro de la app Kudsha, junto al texto completo de cada cuento.'),
   'tales.jpg', (TORAH + '/?a=kd-tales', 'לסרטים באפליקציה', 'Watch in the app', 'Ver en la app')),
 'heroes': (('Kudsha Heroes', 'Kudsha Heroes', 'Kudsha Heroes'),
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
  ('א', ('אברהם אבינו', 'Avraham', 'Avraham'), ('בראשית יב–כה', 'Genesis 12–25', 'Génesis 12–25')),
  ('י', ('יעקב אבינו', 'Yaakov', 'Yaakov'), ('בראשית כה–נ', 'Genesis 25–50', 'Génesis 25–50')),
  ('י', ('יוסף הצדיק', 'Yosef', 'Yosef'), ('בראשית לז–נ', 'Genesis 37–50', 'Génesis 37–50')),
  ('מ', ('משה רבנו', 'Moshe', 'Moshé'), ('שמות ב – דברים לד', 'Exodus 2 – Deuteronomy 34', 'Éxodo 2 – Deuteronomio 34')),
  ('ד', ('דוד המלך', 'King David', 'El rey David'), ('שמואל א טז – מלכים א ב', '1 Samuel 16 – 1 Kings 2', '1 Samuel 16 – 1 Reyes 2')),
]
SERIES_SOON = [
  ('אגדתא', 'Agadeta', 'Agadeta'),
  ('תא חזי', 'Ta Chazi', 'Ta Jazí'),
]
SHOW_UI['series'] = ('סדרות חדשות', 'New series', 'Nuevas series')
SHOW_UI['series_soon'] = ('סדרה חדשה · בקרוב', 'New series · Coming soon', 'Nueva serie · Próximamente')
