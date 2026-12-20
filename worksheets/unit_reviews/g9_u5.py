# -*- coding: utf-8 -*-
# Grade 9 · Unit 5 — A Day in Istanbul · unit review content
UNIT = dict(
    grade=9, unit=5, en='A Day in Istanbul', ar='يومٌ في إسطنبول',
    vocab=[
        ('a few', 'عددٌ قليلٌ من', 'ant: a lot of, many'),
        ('across', 'عَبْرَ · إلى الجهةِ الأخرى', ''),
        ('coin', 'قطعةٌ نقديّةٌ معدنيّة', ''),
        ('crossroads', 'مُفترَقُ طرق', ''),
        ('customer', 'زَبون', 'ant: seller'),
        ('lira', 'ليرة (عملةُ تركيا)', ''),
        ('pay', 'يدفع', ''),
        ('purse', 'محفظةُ نقود', 'syn: wallet'),
        ('take out', 'يُخرِج', ''),
        ('continent', 'قارّة', ''),
        ('empire', 'إمبراطوريّة', ''),
        ('government', 'حكومة', ''),
        ('jewellery', 'مجوهراتٌ · حُليّ', ''),
        ('powerful', 'قويٌّ · ذو نفوذ', 'syn: strong · ant: weak'),
        ('reach', 'يصلُ إلى', 'syn: get to'),
        ('sultan', 'سلطان', 'syn: ruler'),
        ('trade', 'تجارة · يتاجر', ''),
        ('the Bosphorus', 'مضيقُ البوسفور', ''),
        ('Byzantium', 'بيزنطة', ''),
        ('Constantinople', 'القسطنطينيّة', ''),
        ('the Ottoman Empire', 'الدولةُ العثمانيّة', ''),
    ],
    fill=dict(
        bank=['coins', 'crossroads', 'customers', 'purse', 'continents', 'powerful', 'reach', 'trade'],
        items=[
            'I paid for the bread with three ____ because I didn’t have a note.',
            'Turn left at the ____, and you will see the bank.',
            'The shop was empty. There weren’t many ____ today.',
            'She took some money out of her ____.',
            'Istanbul is on two ____: Europe and Asia.',
            'The Ottoman sultans were very rich and ____.',
            'If we leave now, we will ____ the airport by three o’clock.',
            'For centuries, Istanbul was a centre of ____ between East and West.',
        ],
        key=['coins', 'crossroads', 'customers', 'purse', 'continents', 'powerful', 'reach', 'trade'],
    ),
    passage=dict(title='A Present from the Grand Bazaar', paras=[
        'Last spring, Huda and her mother spent a day in Istanbul, a great city on two continents. In the morning, they took a boat '
        'across the Bosphorus from Asia to Europe. There were a lot of tourists on the boat, but there wasn’t much space, so they stood near the window.',
        'Then they walked to the Grand Bazaar. It is one of the oldest markets in the world, and it has more than four thousand shops. '
        'Huda wanted to buy a present for her grandmother. She found a shop that sold jewellery and a shop that sold carpets. '
        'The jewellery shop was full of customers, so they went into the carpet shop.',
        'The carpets were beautiful, but they were very expensive. “How much is this small one?” asked Huda’s mother. '
        '“Two thousand lira,” said the man. They didn’t have much money left, so Huda bought a little silver bracelet instead. '
        'She took a few coins out of her purse and paid for it.',
        'In the afternoon, they visited Topkapi Palace, where the Ottoman sultans once lived. A guide told them that the city was first called '
        'Byzantium and later Constantinople. “It was the centre of a powerful empire, and trade made it rich,” he said. '
        'When they reached their hotel, Huda was tired but happy.',
    ]),
    tf=[
        ('Huda and her mother crossed the Bosphorus by bus.', 'F', 'They crossed it by boat.'),
        ('The Grand Bazaar has more than four thousand shops.', 'T', ''),
        ('Huda bought a carpet for her grandmother.', 'F', 'She bought a little silver bracelet.'),
        ('Huda paid with a few coins.', 'T', ''),
        ('The city was called Constantinople before it was called Byzantium.', 'F', 'It was first called Byzantium, and later Constantinople.'),
    ],
    comp=[
        ('Why did Huda and her mother stand near the window on the boat?', 'Because there wasn’t much space.'),
        ('Why didn’t they go into the jewellery shop?', 'Because it was full of customers.'),
        ('How much was the small carpet?', 'Two thousand lira.'),
        ('Who once lived in Topkapi Palace?', 'The Ottoman sultans.'),
    ],
    synant=[
        ('A word that means “wallet” (paragraph 3): ____________', 'purse'),
        ('The opposite of “a lot of” (paragraph 3): ____________', 'a few'),
        ('The opposite of “weak” (paragraph 4): ____________', 'powerful'),
        ('A word that means “got to” (paragraph 4): ____________', 'reached'),
    ],
    rules=[
        dict(title='a lot of · many · much · a few · a little',
             def_ar='الاسمُ <span class="hl-y">المعدود</span> له مفردٌ وجمع (<span class="en">coin → coins</span>)، والاسمُ <span class="hl-g">غيرُ المعدود</span> لا يُجمَع '
                    '(<span class="en">money · water · jewellery</span>). <span class="en">a lot of</span> مع النوعين، و<span class="en">many</span> للمعدود و<span class="en">much</span> لغيرِ المعدود '
                    '(غالبًا في النفي والسؤال)، و<span class="en">a few</span> عددٌ قليلٌ من المعدود، و<span class="en">a little</span> كمّيّةٌ قليلةٌ من غيرِ المعدود.',
             def_en='Countable: many, a few, How many? · Uncountable: much, a little, How much? · a lot of: both.',
             table=(['Countable (coins, shops)', 'Uncountable (money, water)'],
                    [['a lot of coins', 'a lot of money'], ['not many shops', 'not much time'],
                     ['a few customers', 'a little water'], ['How many coins …?', 'How much money …?']]),
             examples=['There <b>weren’t many</b> customers.', 'I have <b>a little</b> money and <b>a few</b> coins.']),
        dict(title='a / an or the? · أدوات التنكير والتعريف',
             def_ar='<span class="en">a / an</span> مع الاسمِ المفردِ المعدود حينَ نذكرُه <span class="hl-y">أوّلَ مرّة</span> أو نقصدُ أيَّ واحدٍ من نوعِه، و<span class="en">an</span> قبلَ صوتٍ متحرّك '
                    '(<span class="en">an apple · an hour</span>). <span class="en">the</span> لشيءٍ <span class="hl-g">معروفٍ أو ذُكِرَ قبلَ ذلك</span>، ولشيءٍ وحيدٍ من نوعِه '
                    '(<span class="en">the sun</span>)، ومع أسماءٍ مثل <span class="en">the Bosphorus · the Ottoman Empire</span>.',
             def_en='a / an: first mention or any one · the: already known, already mentioned, the only one, and names like the Bosphorus.',
             formula='She found <span class="ing">a</span> shop. → <span class="ing">The</span> shop sold jewellery.',
             examples=['Can I have <b>an</b> orange, please?', 'We took a boat across <b>the</b> Bosphorus.']),
    ],
    summary=('معدود ← <span class="en">many · a few · How many</span> · غيرُ معدود ← <span class="en">much · a little · How much</span> · '
             'أوّلَ مرّة ← <span class="en">a / an</span> · معروف ← <span class="en">the</span>',
             'Countable → many / a few · uncountable → much / a little · first mention → a / an · known → the.'),
    gpages=[
        [
            dict(kind='list', title='Choose · اختر', en='Choose the correct word.', ar='اختر/ي الكلمةَ الصحيحة.',
                 items=['How (many / much) coins have you got?', 'There isn’t (many / much) water in the bottle.',
                        'I have (a few / a little) friends in Istanbul — three or four.', 'Can I have (a few / a little) sugar in my tea, please?',
                        'How (many / much) does this purse cost?', 'There weren’t (many / much) customers in the shop.'], tight=True,
                 key_label='اختر', key='1 many · 2 much · 3 a few · 4 a little · 5 much · 6 many'),
            dict(kind='para', title='a, an or the? · a أم an أم the؟', en='Complete the text with a, an or the.',
                 ar='أكمل/ي النصَّ بـ a أو an أو the.',
                 para='Yesterday I went to (1) ____ old market in Istanbul. I bought (2) ____ orange and (3) ____ small carpet. '
                      '(4) ____ carpet was red and blue, and (5) ____ orange was very sweet. In the afternoon, we took a boat across (6) ____ Bosphorus.',
                 key_label='a / an / the', key='1 an · 2 an · 3 a · 4 The · 5 the · 6 the'),
        ],
        [
            dict(kind='list', title='Ask · اسأل', en='Complete the questions with How much or How many.',
                 ar='أكمل/ي الأسئلةَ بـ How much أو How many.',
                 items=['____ shops are there in the Grand Bazaar?', '____ money have you got?', '____ is this silver bracelet?',
                        '____ continents is Istanbul on?'],
                 key_label='اسأل', key='1 How many · 2 How much · 3 How much · 4 How many'),
            dict(kind='list', title='Correct the mistakes · صحّح الأخطاء', en='Each sentence has one mistake. Correct it.',
                 ar='في كلِّ جملةٍ خطأٌ واحد حسبَ القاعدة. صحّح/يه.',
                 items=['How much coins do you need? ____', 'There are a little shops in this street. ____',
                        'I saw a elephant at the zoo. ____', 'We haven’t got many time. ____',
                        'Istanbul is on a Bosphorus. ____', 'Can I have a few milk, please? ____'],
                 key_label='صحّح الأخطاء', key='1 How many · 2 a few · 3 an elephant · 4 much time · 5 the Bosphorus · 6 a little milk'),
        ],
    ],
)

# ---- enrichment (2026-12): more reading and grammar questions + a writing task
UNIT['tf'].append(('Huda and her mother visited Topkapi Palace in the afternoon.', 'T', ''))
UNIT['mcq'] = [
    ('How did Huda and her mother cross the Bosphorus?', ['by boat', 'by bus', 'by plane'], 'a'),
    ('What did Huda want to buy for her grandmother?', ['a carpet', 'a present', 'a purse'], 'b'),
    ('How did Huda feel at the end of the day?', ['bored and sad', 'tired but happy', 'hungry and angry'], 'b'),
]
UNIT['comp'] += [
    ('Why didn’t they buy the carpet?', 'Because it was very expensive and they didn’t have much money left.'),
    ('What made the city rich?', 'Trade.'),
]
UNIT['ref'] = [
    ('“It” in “It is one of the oldest markets” (paragraph 2): ____________', 'the Grand Bazaar'),
    ('“They” in “They didn’t have much money left” (paragraph 3): ____________', 'Huda and her mother'),
    ('“he” in “he said” (paragraph 4): ____________', 'the guide'),
]
UNIT['synant'] += [
    ('The opposite of “cheap” (paragraph 3): ____________', 'expensive'),
    ('The opposite of “newest” (paragraph 2): ____________', 'oldest'),
]
UNIT['gpages'][0].insert(0, dict(kind='list', title='Countable or uncountable? · معدود أم غيرُ معدود؟', en='Write C (countable) or U (uncountable).',
    ar='اكتب/ي C للاسمِ المعدود و U لغيرِ المعدود.', tight=True,
    items=['money ____', 'coin ____', 'water ____', 'shop ____', 'jewellery ____', 'customer ____'],
    key_label='معدود أم غير معدود', key='1 U · 2 C · 3 U · 4 C · 5 U · 6 C'))
UNIT['gpages'][1].insert(1, dict(kind='para', title='a lot of · a few · a little', en='Complete the text with a lot of, a few or a little.',
    ar='أكمل/ي النصَّ بـ a lot of أو a few أو a little.',
    para='There were (1) ____ tourists on the boat — hundreds of them! I only had (2) ____ money, so I bought (3) ____ small things: '
         'a pen, a postcard and a bracelet. I was very thirsty, so I drank (4) ____ water.',
    key_label='a lot of / a few / a little', key='1 a lot of · 2 a little · 3 a few · 4 a lot of'))
UNIT['gpages'][1][-1]['items'] += ['A sun is very hot today. ____', 'How many money did you pay? ____']
UNIT['writing'] = dict(
    title='A tour for visitors',
    goal_ar='اكتبْ جولةً قصيرةً لزوّارٍ يأتونَ إلى مدينتِك أو قريتِك، في فقرتين: الأماكنُ أوّلًا، ثمَّ طريقُ الوصولِ إليها.',
    goal_en='Write a short tour for visitors to your town or village in two paragraphs: the places, then the directions.',
    steps=[('Write a heading, for example: A morning in Hebron', 'اكتبْ عنوانًا للجولة.'),
           ('Paragraph 1: Name two places and a café. Say where they are and why they are special.', 'الفقرةُ الأولى: اذكرْ مكانين ومقهًى، وأين يقعُ كلٌّ منها، ولماذا هو مميّز.'),
           ('Paragraph 2: Give the directions from the start to each place.', 'الفقرةُ الثانية: صِفِ الطريقَ من نقطةِ البدايةِ إلى كلِّ مكان.'),
           ('Use a / an for something new and the for something the reader knows.', 'استعملْ a / an للشيءِ الجديد، وthe للشيءِ المعروف.')],
    useful=['A good place to start is …', 'It is near …', 'Go across …', 'Turn left / right at the crossroads.', 'Walk past …', 'You will see …'],
    prompt_en='Write your tour (two short paragraphs).', prompt_ar='اكتبْ جولتَك (فقرتانِ قصيرتان).', lines=13)
