# -*- coding: utf-8 -*-
# Grade 9 · Unit 1 — Getting to Palestine · unit review content
UNIT = dict(
    grade=9, unit=1, en='Getting to Palestine', ar='الوصولُ إلى فلسطين',
    vocab=[
        ('airport', 'مَطار', ''),
        ('attendant', 'مُضيفُ / مُضيفةُ طيران', 'ant: passenger'),
        ('captain', 'قائدُ الطائرة', 'syn: pilot'),
        ('complete', 'يُكمِلُ · يملأُ (استمارة)', 'syn: fill in, finish'),
        ('land', 'تهبطُ (الطائرة)', 'ant: take off'),
        ('landing card', 'بطاقةُ الوصول', ''),
        ('passport', 'جوازُ السفر', ''),
        ('right now', 'الآنَ مباشرةً', 'syn: immediately · ant: later'),
        ('take off', 'تُقلِعُ (الطائرة)', 'ant: land'),
        ('community', 'مجتمعٌ · جماعةٌ محلّيّة', ''),
        ('gate', 'بوّابة', 'syn: entrance'),
        ('guide', 'مُرشِدٌ · دليلٌ سياحيّ', ''),
        ('local', 'محلّيّ', 'ant: foreign'),
        ('museum', 'مُتحَف', ''),
        ('mini-bus', 'حافلةٌ صغيرة', ''),
        ('schedule', 'جدولُ مواعيد', 'syn: timetable, plan'),
        ('site', 'مَوقِعٌ (مكان)', 'syn: place'),
        ('through', 'عَبْرَ · مِن خلال', ''),
        ('village', 'قرية', 'ant: city'),
        ('religious', 'دينيّ', 'syn: holy'),
        ('Damascus Gate', 'بابُ العامود (في القدس)', ''),
    ],
    fill=dict(
        bank=['passport', 'complete', 'land', 'attendant', 'schedule', 'guide', 'through', 'local'],
        items=[
            'You must show your ____ at the airport before you travel.',
            'Please ____ this landing card before you leave the plane.',
            'The plane is going to ____ at Amman airport in twenty minutes.',
            'The flight ____ brought us some water and a sandwich.',
            'According to the ____, our mini-bus leaves at 8:30 tomorrow.',
            'Our ____ showed us the old streets and told us their history.',
            'We walked ____ Damascus Gate into the Old City.',
            'We bought fresh bread from a ____ bakery near the market.',
        ],
        key=['passport', 'complete', 'land', 'attendant', 'schedule', 'guide', 'through', 'local'],
    ),
    passage=dict(title='A Trip to Palestine', paras=[
        'Rami Saleh is fifteen. He lives in Chicago with his family, but his grandparents live in a village near Ramallah. '
        'This summer, Rami and his parents are flying to Amman, and then they are travelling to Palestine by bus. '
        'Rami is very excited because it is his first visit.',
        'On the plane, a friendly attendant gives Rami a landing card. He completes it carefully and puts it in his passport. '
        '“We are landing in thirty minutes,” says the captain. Rami looks out of the window and sees the desert below.',
        'The family’s schedule is busy. Tomorrow they are visiting Jerusalem with a local guide. The mini-bus leaves the hotel at '
        'eight o’clock, and the tour starts at nine. They are walking through Damascus Gate into the Old City, and they are visiting '
        'the religious sites and a small museum.',
        'Next week, Rami is staying with his grandparents. His grandfather gets up early every day and works on his farm. '
        '“In our community, everybody helps,” he says. Rami wants to learn about his family’s history, and he is not going home '
        'before he sees every corner of the village.',
    ]),
    tf=[
        ('Rami’s grandparents live in Chicago.', 'F', 'They live in a village near Ramallah.'),
        ('This is Rami’s first visit to Palestine.', 'T', ''),
        ('The captain gives Rami a landing card.', 'F', 'A friendly attendant gives him the card.'),
        ('The tour of Jerusalem starts at nine o’clock.', 'T', ''),
        ('Rami’s grandfather gets up late every day.', 'F', 'He gets up early every day.'),
    ],
    comp=[
        ('How is Rami’s family travelling from Amman to Palestine?', 'They are travelling by bus.'),
        ('What does Rami do with the landing card?', 'He completes it carefully and puts it in his passport.'),
        ('Who is going with the family to Jerusalem?', 'A local guide.'),
        ('What does Rami want to learn about?', 'He wants to learn about his family’s history.'),
    ],
    synant=[
        ('A word that means “fills in” (paragraph 2): ____________', 'completes'),
        ('The opposite of “taking off” (paragraph 2): ____________', 'landing'),
        ('A word that means “timetable” (paragraph 3): ____________', 'schedule'),
        ('The opposite of “foreign” (paragraph 3): ____________', 'local'),
    ],
    rules=[
        dict(title='Present Continuous · المضارع المستمرّ (now & future plans)',
             def_ar='نستعملُ المضارعَ المستمرَّ لحدثٍ <span class="hl-y">يجري الآن</span>، ولـ<span class="hl-g">خطّةٍ مرتَّبةٍ</span> في المستقبلِ القريب '
                    'مع كلمةِ زمنٍ مستقبليّة مثل <span class="en">tomorrow · next week · this summer</span>.',
             def_en='We use the present continuous for actions happening now and for fixed plans in the near future.',
             formula='am / is / are + verb<span class="ing">-ing</span>',
             facts=[('الإملاء: <span class="en">arrive → arriving</span> (نحذفُ e) · <span class="en">sit → sitting</span> (نُضاعفُ الحرفَ الأخير).',
                     'Spelling: drop the silent -e · double the last consonant in short verbs.'),
                    ('النفي: <span class="en">am not / isn’t / aren’t + V-ing</span> · السؤال: <span class="en">Are you staying …?</span>',
                     'Negative: am not / isn’t / aren’t + V-ing · Question: Are you … ?')],
             examples=['Look! The plane <b>is landing</b> now.', 'We <b>are visiting</b> Jerusalem tomorrow.']),
        dict(title='Present Simple · المضارع البسيط (routines & timetables)',
             def_ar='نستعملُ المضارعَ البسيطَ لـ<span class="hl-y">العاداتِ والأحداثِ المنتظمة</span>، ولـ<span class="hl-g">المواعيدِ الثابتةِ في الجداول</span> '
                    'حتّى لو كانت في المستقبل (رحلاتُ الطيران، الحافلات، بدايةُ الجولات).',
             def_en='We use the present simple for routines and regular actions, and for fixed timetables, even in the future.',
             formula='I / you / we / they + verb &nbsp;|&nbsp; he / she / it + verb<span class="ing">-s / -es</span>',
             facts=[('<span class="en">go → goes · watch → watches · fly → flies · play → plays</span>',
                     'Add -s, or -es after -o, -s, -sh, -ch, -x; consonant + y → -ies.'),
                    ('النفي: <span class="en">don’t / doesn’t + verb</span> · السؤال: <span class="en">Does the bus leave at 8?</span>',
                     'Negative: don’t / doesn’t + verb · Question: Do / Does … ?')],
             table=(['Present continuous', 'Present simple'],
                    [['now: Rami <b>is reading</b> his landing card.', 'routine: Rami <b>reads</b> every evening.'],
                     ['plan: We <b>are leaving</b> tomorrow.', 'timetable: The bus <b>leaves</b> at 8:00.']]),
             examples=['The flight <b>leaves</b> at 10:15 tomorrow.', 'Grandad <b>gets up</b> early every day.']),
    ],
    summary=('خطّةٌ شخصيّةٌ مرتَّبة أو حدثٌ يجري الآن ← <span class="en">am/is/are + V-ing</span> · عادةٌ أو جدولٌ ثابت ← <span class="en">V / V-s</span>',
             'A personal plan or an action now → present continuous · a routine or a timetable → present simple.'),
    gpages=[
        [
            dict(kind='list', title='Now or Future? · الآن أم المستقبل؟', en='Write N (happening now) or F (a future plan).',
                 ar='اكتب/ي N إذا كان الحدثُ يجري الآن، أو F إذا كان خطّةً في المستقبل.',
                 items=['Hurry up! The mini-bus is leaving. ____', 'We are flying to Amman next Monday. ____',
                        'Be quiet, please — the captain is speaking. ____', 'My uncle is meeting us at the airport tomorrow. ____',
                        'Look! Those children are waving at the plane. ____'],
                 key_label='الآن أم المستقبل', key='1 N · 2 F · 3 N · 4 F · 5 N'),
            dict(kind='list', title='Complete · أكمل', en='Complete with the present continuous or the present simple of the verbs.',
                 ar='أكمل/ي بالمضارعِ المستمرّ أو المضارعِ البسيطِ للأفعالِ بين القوسين.',
                 items=['Look! The plane ____ (take off) right now.', 'The flight to Amman ____ (leave) at 10:15 every Monday.',
                        'We ____ (visit) the museum next Saturday. It’s all arranged.', 'My grandmother ____ (get up) early every morning.',
                        'The tour ____ (start) at nine tomorrow, so don’t be late.', 'What ____ you ____ (do) this evening?'],
                 key_label='أكمل', key='1 is taking off · 2 leaves · 3 are visiting · 4 gets up · 5 starts · 6 are … doing'),
        ],
        [
            dict(kind='rewrite', title='The Schedule · الجدول', en='Write sentences about the tour schedule. Use the present simple.',
                 ar='اكتب/ي جملًا عن جدولِ الجولةِ بالمضارعِ البسيط.',
                 items=['the mini-bus / leave / the hotel / at 8:00', 'the tour / start / at Damascus Gate / at 9:00',
                        'the museum / open / at 10:30', 'we / have / lunch / at 1:00'],
                 key_label='الجدول', key='1 The mini-bus leaves the hotel at 8:00. · 2 The tour starts at Damascus Gate at 9:00. · '
                                         '3 The museum opens at 10:30. · 4 We have lunch at 1:00.'),
            dict(kind='list', title='Correct the verbs · صحّح الأفعال', en='Correct the verbs between brackets.',
                 ar='صحّح/ي الأفعالَ بين القوسين حسبَ القاعدة.',
                 items=['Listen! Somebody (knock) ____ at the door.', 'Rami usually (fly) ____ to Palestine in the summer.',
                        'We (stay) ____ with my aunt next weekend. We booked it last month.', 'The museum (open) ____ at nine o’clock every day.',
                        'Sami (not / come) ____ to the party tomorrow — he is busy.', '(you / go) ____ to Jericho next week?'],
                 key_label='صحّح الأفعال', key='1 is knocking · 2 flies · 3 are staying · 4 opens · 5 isn’t coming · 6 Are you going'),
        ],
    ],
)

# ---- enrichment (2026-12): more reading and grammar questions + a writing task
UNIT['tf'].append(('Rami and his family are visiting a small museum in Jerusalem.', 'T', ''))
UNIT['mcq'] = [
    ('Where do Rami’s grandparents live?', ['in Chicago', 'in a village near Ramallah', 'in Amman'], 'b'),
    ('Who gives Rami a landing card?', ['the captain', 'the guide', 'a friendly attendant'], 'c'),
    ('What time does the mini-bus leave the hotel?', ['at eight o’clock', 'at nine o’clock', 'at ten o’clock'], 'a'),
]
UNIT['comp'] += [
    ('Why is Rami very excited?', 'Because it is his first visit.'),
    ('What does Rami see out of the window?', 'He sees the desert below.'),
]
UNIT['ref'] = [
    ('“He” in “He completes it carefully” (paragraph 2): ____________', 'Rami'),
    ('“it” in “He completes it carefully” (paragraph 2): ____________', 'the landing card'),
    ('“he” in “he says” (paragraph 4): ____________', 'Rami’s grandfather'),
]
UNIT['synant'] += [
    ('A word that means “trip” (paragraph 1): ____________', 'visit'),
    ('The opposite of “late” (paragraph 4): ____________', 'early'),
]
UNIT['gpages'][0].insert(0, dict(kind='list', title='Choose · اختر', en='Choose the correct form.', ar='اختر/ي الصيغةَ الصحيحة.', tight=True,
    items=['The train to Jericho (leaves / is leaving) at 7:00 every morning.', 'Shh! The baby (sleeps / is sleeping).',
           'We (fly / are flying) to Amman tomorrow. We booked the tickets last week.', 'My father (drives / is driving) to work every day.',
           'Look! It (rains / is raining).'],
    key_label='اختر', key='1 leaves · 2 is sleeping · 3 are flying · 4 drives · 5 is raining'))
UNIT['gpages'][1].insert(1, dict(kind='rewrite', title='Negatives & questions · النفي والسؤال', en='Change the sentences as shown in brackets.',
    ar='حوِّل/ي الجملَ كما هو مطلوبٌ بين القوسين.',
    items=['They are visiting the museum tomorrow. (negative)', 'The bus leaves at 8:00. (question)',
           'Rami is staying with his grandparents. (question)', 'The museum opens on Fridays. (negative)'],
    key_label='النفي والسؤال', key=''))
UNIT['gpages'][1][-1]['items'] += ['The plane (land) ____ in Amman at 3:15 tomorrow afternoon. It’s on the timetable.',
                                   'Hurry up! Everybody (wait) ____ for you.']
UNIT['writing'] = dict(
    title='An email about your trip',
    goal_ar='تخيّلْ أنّك وصلتَ إلى فلسطينَ في رحلة. اكتبْ رسالةً إلكترونيّةً قصيرةً إلى صديقٍ أو قريب: أخبرْه أنّك وصلتَ بسلام، وماذا ستفعلُ في الأيّامِ القادمة.',
    goal_en='Imagine you have arrived in Palestine on a trip. Write a short email to a friend or a relative.',
    steps=[('Start: To … / Subject … / Dear …,', 'ابدأْ بالبيانات: إلى مَن؟ وما الموضوع؟ ثمَّ التحيّة Dear …,'),
           ('Paragraph 1: Say that you have arrived. Write about the journey.', 'الفقرةُ الأولى: قلْ إنّك وصلتَ بسلام، وصِفِ الرحلةَ باختصار.'),
           ('Paragraph 2: Write your plans for the next days and the times on your schedule.', 'الفقرةُ الثانية: خططُك للأيّامِ القادمة (am / is / are + V-ing)، ومواعيدُ الجدول (المضارعُ البسيط).'),
           ('Finish: Best wishes, + your name.', 'الخاتمة: Best wishes ثمَّ اسمُك.')],
    useful=['We have arrived safely.', 'The journey was long, but …', 'Tomorrow we are visiting …', 'Next week I am staying with …',
            'The bus leaves at …', 'The tour starts at …'],
    frame='To: ______________ &nbsp;&nbsp; Subject: ______________<br>Dear ______________,',
    prompt_en='Write your email (8–10 sentences).', prompt_ar='اكتبْ رسالتَك (8–10 جمل).', lines=10)
