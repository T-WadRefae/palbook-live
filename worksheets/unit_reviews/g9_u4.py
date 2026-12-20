# -*- coding: utf-8 -*-
# Grade 9 · Unit 4 — A Great Leader · unit review content
UNIT = dict(
    grade=9, unit=4, en='A Great Leader', ar='قائدٌ عظيم',
    vocab=[
        ('anyway', 'على أيّةِ حال', ''),
        ('as well as', 'بالإضافةِ إلى · فضلًا عن', ''),
        ('behave', 'يتصرَّف · يسلك', ''),
        ('certainly', 'بالتأكيد · حقًّا', 'syn: definitely'),
        ('enemy', 'عدوّ', 'ant: friend'),
        ('fair', 'عادلٌ · مُنصِف', 'ant: unfair'),
        ('get on (a bus)', 'يصعدُ (الحافلة)', 'ant: get off'),
        ('leader', 'قائد', ''),
        ('remind', 'يُذكِّر', ''),
        ('ruler', 'حاكم', 'syn: king'),
        ('battle', 'معركة', 'syn: fight'),
        ('defeat', 'يَهزِم', 'syn: beat'),
        ('die', 'يموت', 'ant: live'),
        ('God', 'الله · إله', ''),
        ('peace', 'سلام', 'ant: war'),
        ('prophet', 'نبيّ', ''),
        ('respect', 'يحترم · احترام', ''),
        ('crusade', 'حملةٌ صليبيّة', ''),
        ('believe', 'يؤمن · يعتقد', 'syn: think'),
        ('free', 'حُرّ · يُحرِّر', ''),
    ],
    fill=dict(
        bank=['leader', 'enemies', 'fair', 'battle', 'defeated', 'peace', 'reminds', 'behave'],
        items=[
            'A good ____ listens to the people and makes wise decisions.',
            'Salah Al-Din was ____ to everyone — rich and poor.',
            'The two armies met in a great ____ near Tiberias.',
            'Salah Al-Din’s army ____ the Crusaders at Hittin in 1187.',
            'Even his ____ respected him because he kept his word.',
            'After many years of war, people wanted to live in ____.',
            'This old photo ____ me of my first day at school.',
            'Our teacher asked us to ____ well on the school trip.',
        ],
        key=['leader', 'fair', 'battle', 'defeated', 'enemies', 'peace', 'reminds', 'behave'],
    ),
    passage=dict(title='A Fair Leader', paras=[
        'Salah Al-Din was born in Tikrit in 1137. When he was a young man, he joined his uncle’s army, and soon people noticed that he was '
        'a brave and fair leader. By 1174, he had become the ruler of Egypt and Syria.',
        'At that time, the Crusaders were ruling Jerusalem. They had taken the city in 1099, and many people there were living in fear. '
        'Salah Al-Din believed that the city should be free again.',
        'In July 1187, while the Crusader army was marching across the hot, dry hills near Tiberias, Salah Al-Din’s soldiers attacked it. '
        'The Crusaders were very thirsty because they had not found any water. Salah Al-Din defeated them at the Battle of Hittin, '
        'and a few months later he entered Jerusalem.',
        'Salah Al-Din behaved very differently from the Crusaders. They had killed many people when they captured the city, but he let '
        'the people leave safely, and he respected the holy places of all religions. Even his enemies respected him. When he died in '
        'Damascus in 1193, he had given most of his money to the poor.',
    ]),
    tf=[
        ('Salah Al-Din was born in Damascus.', 'F', 'He was born in Tikrit.'),
        ('The Crusaders had taken Jerusalem in 1099.', 'T', ''),
        ('The Crusader soldiers had plenty of water at Hittin.', 'F', 'They were very thirsty; they had not found any water.'),
        ('Salah Al-Din let the people of Jerusalem leave safely.', 'T', ''),
        ('Salah Al-Din’s enemies did not respect him.', 'F', 'Even his enemies respected him.'),
    ],
    comp=[
        ('What had Salah Al-Din become by 1174?', 'He had become the ruler of Egypt and Syria.'),
        ('What was the Crusader army doing when Salah Al-Din’s soldiers attacked it?', 'It was marching across the hot, dry hills near Tiberias.'),
        ('Why were the Crusaders thirsty?', 'Because they had not found any water.'),
        ('How did Salah Al-Din behave differently from the Crusaders?', 'He let the people leave safely and respected the holy places of all religions.'),
    ],
    synant=[
        ('A word that means “treating everyone in the same way” (paragraph 1): ____________', 'fair'),
        ('A word that means “not ruled by others” (paragraph 2): ____________', 'free'),
        ('A word that means “beat (in a battle)” (paragraph 3): ____________', 'defeated'),
        ('The opposite of “friends” (paragraph 4): ____________', 'enemies'),
    ],
    rules=[
        dict(title='Past Continuous & Past Simple · long & short actions',
             def_ar='<span class="hl-y">الماضي المستمرّ</span> لحدثٍ <span class="hl-y">طويلٍ</span> كانَ يجري في الماضي، و<span class="hl-g">الماضي البسيط</span> لحدثٍ '
                    '<span class="hl-g">قصيرٍ</span> قطعَه أو حدثَ في أثنائه. نستعملُ <span class="en">while</span> مع الحدثِ الطويل، و<span class="en">when</span> مع الحدثِ القصيرِ غالبًا.',
             def_en='Past continuous = the long action in progress · past simple = the short action that happened during it. while + long action · when + short action.',
             formula='while + was/were + V<span class="ing">-ing</span>, … + V2 &nbsp;|&nbsp; … was/were + V-ing <span class="ing">when</span> … + V2',
             examples=['<b>While</b> the army <b>was marching</b>, the soldiers <b>attacked</b>.', 'I <b>was reading</b> <b>when</b> my brother <b>called</b>.']),
        dict(title='Past Perfect · الماضي التامّ (earlier & later actions)',
             def_ar='نستعملُ الماضيَ التامَّ للحدثِ <span class="hl-y">الأسبقِ</span> من حدثَين في الماضي، والماضيَ البسيطَ للحدثِ <span class="hl-g">اللاحق</span>. '
                    'ويكثرُ مع <span class="en">after · before · when · by (1174)</span>، ومع <span class="en">because</span> لذكرِ السبب.',
             def_en='Past perfect = the earlier of two past actions; past simple = the later one. Often with after, before, when, by and because.',
             formula='had + V<span class="ing">3</span> (earlier) &nbsp;→&nbsp; V2 (later)',
             table=(['Earlier action (past perfect)', 'Later action (past simple)'],
                    [['The Crusaders <b>had taken</b> the city in 1099.', 'Salah Al-Din <b>freed</b> it in 1187.'],
                     ['They <b>had not found</b> any water.', 'They <b>were</b> very thirsty.']]),
             examples=['<b>After</b> he <b>had become</b> ruler, he <b>took</b> Damascus.', 'Sami couldn’t open the door <b>because</b> he <b>had lost</b> his key.']),
    ],
    summary=('طويلٌ في الماضي ← <span class="en">was/were + V-ing</span> · قصيرٌ ← <span class="en">V2</span> · '
             'الأسبقُ من حدثَين ← <span class="en">had + V3</span>',
             'Long action → past continuous · short action → past simple · the earlier action → past perfect.'),
    gpages=[
        [
            dict(kind='list', title='Long & short · طويل وقصير', en='Complete with the past continuous or the past simple.',
                 ar='أكمل/ي بالماضي المستمرِّ أو الماضي البسيط.',
                 items=['While I ____ (read) about Salah Al-Din, my brother ____ (call) me.',
                        'The soldiers ____ (march) across the hills when the battle ____ (start).',
                        'When the teacher ____ (come) in, we ____ (talk) about the trip.',
                        'Waleed ____ (fall) while he ____ (get) on the bus.'],
                 key_label='طويل وقصير', key='1 was reading / called · 2 were marching / started · 3 came / were talking · 4 fell / was getting'),
            dict(kind='rewrite', title='Join the actions · اربط الحدثين', en='Join the two actions in one sentence. Use the past perfect for the earlier action.',
                 ar='اربط/ي الحدثين في جملةٍ واحدة، واستعمل/ي الماضيَ التامَّ للحدثِ الأسبق.',
                 items=['I finished my homework. Then I watched TV. (After …)', 'The bus left. Then Jamie arrived at the bus stop. (When …)',
                        'Sami lost his key. He couldn’t open the door. (… because …)'],
                 key_label='اربط الحدثين', key='1 After I had finished my homework, I watched TV. · 2 When Jamie arrived at the bus stop, the bus had left. · '
                                                '3 Sami couldn’t open the door because he had lost his key.'),
        ],
        [
            dict(kind='rewrite', title='Give a reason · اذكر السبب', en='Answer the questions. Use because + the past perfect.',
                 ar='أجب/أجيبي عن الأسئلةِ بـ because والماضي التامّ.',
                 items=['Why was Lina hungry? (not / eat breakfast)', 'Why was the library dark? (everybody / go home)',
                        'Why were the Crusaders thirsty? (not / find any water)'],
                 key_label='اذكر السبب', key='1 Because she hadn’t eaten breakfast. · 2 Because everybody had gone home. · 3 Because they hadn’t found any water.'),
            dict(kind='list', title='Correct the verbs · صحّح الأفعال', en='Correct the verbs between brackets.',
                 ar='صحّح/ي الأفعالَ بين القوسين حسبَ القاعدة.',
                 items=['While we (walk) ____ to school, it started to rain.', 'When I arrived, the film (already / start) ____.',
                        'Salah Al-Din (free) ____ Jerusalem in 1187.', 'She was sad because she (lose) ____ her purse.',
                        'What (you / do) ____ at eight o’clock last night?', 'The library (close) ____ before Jamie got there.'],
                 key_label='صحّح الأفعال', key='1 were walking · 2 had already started · 3 freed · 4 had lost · 5 were you doing · 6 had closed'),
        ],
    ],
)

# ---- enrichment (2026-12): more reading and grammar questions + a writing task
UNIT['tf'].append(('Salah Al-Din died in Damascus.', 'T', ''))
UNIT['mcq'] = [
    ('When did the Crusaders take Jerusalem?', ['in 1099', 'in 1137', 'in 1187'], 'a'),
    ('Where did the Battle of Hittin happen?', ['near Damascus', 'near Tiberias', 'near Tikrit'], 'b'),
    ('What did Salah Al-Din give to the poor?', ['his horses', 'most of his money', 'his palace'], 'b'),
]
UNIT['comp'] += [
    ('Whose army did Salah Al-Din join when he was a young man?', 'His uncle’s army.'),
    ('What had the Crusaders done when they captured the city?', 'They had killed many people.'),
]
UNIT['ref'] = [
    ('“he” in “he joined his uncle’s army” (paragraph 1): ____________', 'Salah Al-Din'),
    ('“They” in “They had taken the city in 1099” (paragraph 2): ____________', 'the Crusaders'),
    ('“it” in “Salah Al-Din’s soldiers attacked it” (paragraph 3): ____________', 'the Crusader army'),
]
UNIT['synant'] += [
    ('A word that means “not afraid” (paragraph 1): ____________', 'brave'),
    ('The opposite of “wet” (paragraph 3): ____________', 'dry'),
]
UNIT['gpages'][0].insert(0, dict(kind='list', title='Choose · اختر', en='Choose the correct form.', ar='اختر/ي الصيغةَ الصحيحة.', tight=True,
    items=['When I arrived, my friends (had left / have left).', 'It (was raining / rained) when we left the house.',
           'While she (cooked / was cooking), the phone rang.', 'He couldn’t pay because he (had forgotten / was forgetting) his purse.'],
    key_label='اختر', key='1 had left · 2 was raining · 3 was cooking · 4 had forgotten'))
UNIT['gpages'][1].insert(0, dict(kind='rewrite', title='Make questions · كوّن أسئلة', en='Make questions in the past continuous.',
    ar='كوِّن/ي أسئلةً بالماضي المستمرّ.',
    items=['What / you / do / at seven o’clock yesterday evening?', 'Where / Jamie / go / when he lost the book?',
           'What / the soldiers / do / when the battle started?'],
    key_label='كوّن أسئلة', key='1 What were you doing at seven o’clock yesterday evening? · 2 Where was Jamie going when he lost the book? · '
                              '3 What were the soldiers doing when the battle started?'))
UNIT['gpages'][1][-1]['items'] += ['By 1174, Salah Al-Din (become) ____ the ruler of Egypt.', 'The children (play) ____ in the garden when it started to snow.']
UNIT['writing'] = dict(
    title='Write a story from notes',
    goal_ar='حوِّلِ الملاحظاتِ القصيرةَ أدناه إلى قصّةٍ كاملةٍ بضميرِ الغائب (she / her)، كما فعلنا في قصّةِ جيمي.',
    goal_en='Turn the short notes below into a full story in the third person, like Jamie’s story.',
    steps=[('Read the notes. Write full sentences in the past.', 'اقرأِ الملاحظاتِ واكتبْ جملًا كاملةً في الماضي.'),
           ('Use while + the past continuous for the long action.', 'استعملْ while مع الماضي المستمرّ للحدثِ الطويل.'),
           ('Use had + V3 for the earlier action.', 'استعملِ الماضيَ التامَّ (had + V3) للحدثِ الأسبق.'),
           ('Join your ideas with and, but, so, then, finally.', 'اربطْ أفكارَك بـ and وbut وso وthen وfinally.')],
    useful=['One Saturday morning, …', 'While she was …', 'She saw …', 'She had never …', 'Then …', 'Finally, …'],
    frame='<b>Title: A lucky day</b><br>• Saturday morning — Lina / walk to the market with her little brother<br>• while / cross the road — see a purse on the ground<br>'
          '• look inside — find some money and an ID card<br>• take it to the police station<br>• the owner / already / report it lost — very happy — thank Lina',
    prompt_en='Write the story (8–10 sentences).', prompt_ar='اكتبِ القصّة (8–10 جمل).', lines=9)
