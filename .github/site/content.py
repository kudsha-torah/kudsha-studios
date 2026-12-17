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
