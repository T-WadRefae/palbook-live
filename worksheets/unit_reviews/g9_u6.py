# -*- coding: utf-8 -*-
# Grade 9 · Unit 6 — Palestinian Success Stories · unit review content
UNIT = dict(
    grade=9, unit=6, en='Palestinian Success Stories', ar='قصصُ نجاحٍ فلسطينيّة',
    vocab=[
        ('expert', 'خبيرٌ · مختصّ', 'ant: beginner'),
        ('geography', 'الجغرافيا', ''),
        ('identity', 'هويّة', ''),
        ('independent', 'مستقلّ', 'syn: free'),
        ('point (v)', 'يُشيرُ · يتّجه', ''),
        ('title', 'عنوان (كتاب)', 'syn: name'),
        ('towards', 'نحوَ · باتّجاه', 'ant: away from'),
        ('whole', 'كاملٌ · بأكمله', 'syn: all'),
        ('advantage', 'ميزةٌ · فائدة', 'ant: disadvantage'),
        ('by hand', 'يدويًّا · باليد', 'ant: by machine'),
        ('efficient(ly)', 'فعّال · بكفاءة', ''),
        ('factory', 'مصنع', ''),
        ('industry', 'صناعة', ''),
        ('marble', 'رُخام', ''),
        ('per cent (%)', 'بالمئة (٪)', ''),
        ('point (.)', 'فاصلةٌ عشريّة', ''),
        ('provide', 'يُوفِّرُ · يُقدِّم', 'syn: give'),
        ('quarry', 'مَحجَرٌ · مَقلَعُ حجارة', ''),
    ],
    fill=dict(
        bank=['experts', 'independent', 'whole', 'by hand', 'quarry', 'factory', 'efficiently', 'provide'],
        items=[
            'Our new school books were written by teachers and other ____.',
            'Every country wants to be free and ____.',
            'The ____ class went on the trip — nobody stayed at home.',
            'In the past, stone was cut ____ with simple tools.',
            'First, the big stones are taken out of the ____ near Hebron.',
            'Then the stones are carried to a ____, where they are cut.',
            'Modern machines work quickly and ____.',
            'The stone industry helps to ____ work for thousands of people.',
        ],
        key=['experts', 'independent', 'whole', 'by hand', 'quarry', 'factory', 'efficiently', 'provide'],
    ),
    passage=dict(title='The Soap of Nablus', paras=[
        'Nablus has been famous for its soap for hundreds of years. The soap is made from olive oil, which is produced by farmers in the '
        'hills around the city. It is a successful Palestinian industry, and it provides work for many families.',
        'In the old soap factories, the oil is heated in big pots with water and a kind of salt. The mixture is stirred for several days. '
        'Then it is poured onto the floor and left to dry. After that, the soap is cut by hand into small pieces, and each piece is '
        'stamped with the name of the factory.',
        'Next, the pieces are piled up in tall towers. Air passes through the towers, so the soap dries slowly. It is kept like this for '
        'several months. Experts say that this is the secret of its quality.',
        'In the past, the soap was carried to other cities by camel. Today it is sent all over the world by lorry, ship and plane. '
        'Some factories now use machines, which work more efficiently, but many people still prefer the soap that was made by hand. '
        'For many Palestinians, Nablus soap is a small but important part of their identity.',
    ]),
    tf=[
        ('Nablus soap is made from olive oil.', 'T', ''),
        ('In the old factories, the soap is cut by machine.', 'F', 'It is cut by hand.'),
        ('The pieces of soap are dried quickly in an oven.', 'F', 'They are piled up in towers and dry slowly for several months.'),
        ('In the past, the soap was carried to other cities by camel.', 'T', ''),
        ('Nobody likes hand-made soap any more.', 'F', 'Many people still prefer the soap that was made by hand.'),
    ],
    comp=[
        ('Who produces the olive oil for the soap?', 'Farmers in the hills around the city.'),
        ('What is stamped on each piece of soap?', 'The name of the factory.'),
        ('How long is the soap kept in the towers?', 'For several months.'),
        ('How is the soap sent around the world today?', 'By lorry, ship and plane.'),
    ],
    synant=[
        ('A word that means “gives” (paragraph 1): ____________', 'provides'),
        ('The opposite of “by machine” (paragraph 2): ____________', 'by hand'),
        ('The opposite of “quickly” (paragraph 3): ____________', 'slowly'),
        ('A word that means “people who know a lot about something” (paragraph 3): ____________', 'Experts'),
    ],
    rules=[
        dict(title='Present Simple Passive · المبنيّ للمجهول في المضارع البسيط',
             def_ar='نستعملُ المبنيَّ للمجهولِ حينَ يكونُ <span class="hl-y">الحدثُ أو الشيءُ</span> أهمَّ من الفاعل، أو حينَ يكونُ الفاعلُ مجهولًا. '
                    'المفعولُ يصيرُ في <span class="hl-p">بدايةِ الجملة</span>، ثمَّ <span class="en">am / is / are</span>، ثمَّ التصريفُ الثالث.',
             def_en='We use the passive when the action or the thing is more important than the doer: object first + am / is / are + past participle.',
             formula='am / is / are + V<span class="ing">3</span>',
             table=(['Active', 'Passive'],
                    [['Farmers <b>produce</b> the oil.', 'The oil <b>is produced</b> (by farmers).'],
                     ['They <b>cut</b> the stones by hand.', 'The stones <b>are cut</b> by hand.']]),
             examples=[]),
        dict(title='Past Simple Passive · المبنيّ للمجهول في الماضي البسيط (+ by)',
             def_ar='في الماضي نستعملُ <span class="en">was / were</span> + التصريفَ الثالث. ونضيفُ <span class="en">by</span> + الفاعل '
                    '<span class="hl-g">فقط إذا كانَ مهمًّا</span> أن نعرفَه (<span class="en">by the Romans · by Palestinian experts</span>).',
             def_en='Past: was / were + past participle. Add by + the doer only when it is important to know who did it.',
             formula='was / were + V<span class="ing">3</span> (+ <span class="ing">by</span> + doer)',
             examples=['The new school <b>was built</b> in 2020.', 'These books <b>were written by</b> Palestinian experts.',
                       'In the past, the soap <b>was carried</b> by camel.']),
    ],
    summary=('المضارع ← <span class="en">am / is / are + V3</span> · الماضي ← <span class="en">was / were + V3</span> · '
             'الفاعلُ مهمّ ← <span class="en">by</span> + الفاعل',
             'Present passive: am/is/are + V3 · past passive: was/were + V3 · add by + doer only when it matters.'),
    gpages=[
        [
            dict(kind='rewrite', title='Present passive · المضارع', en='Change into the present simple passive.',
                 ar='حوّل/ي الجملَ إلى المبنيِّ للمجهولِ في المضارعِ البسيط.',
                 items=['Farmers pick the olives in October.', 'Workers cut the stone into blocks.',
                        'They send the soap to many countries.', 'People speak Arabic in Palestine.'],
                 key_label='المضارع', key='1 The olives are picked in October. · 2 The stone is cut into blocks. · '
                                          '3 The soap is sent to many countries. · 4 Arabic is spoken in Palestine.'),
            dict(kind='rewrite', title='Past passive · الماضي', en='Change into the past simple passive. Use by only when the doer is important.',
                 ar='حوّل/ي إلى المبنيِّ للمجهولِ في الماضي، واستعمل/ي by فقط إذا كانَ الفاعلُ مهمًّا.',
                 items=['Workers built the new school in 2020.', 'Teachers and experts wrote the new books.', 'The Romans built this road.'],
                 key_label='الماضي', key='1 The new school was built in 2020. · 2 The new books were written by teachers and experts. · '
                                         '3 This road was built by the Romans.'),
        ],
        [
            dict(kind='para', title='Past or present? · ماضٍ أم مضارع؟', en='Complete with the present or the past simple passive of the verbs.',
                 ar='أكمل/ي بالمبنيِّ للمجهولِ في المضارعِ أو الماضي.',
                 para='Today, stone (1) ____ (cut) by machines, but in the past it (2) ____ (cut) by hand. The big blocks (3) ____ (take) to a factory, '
                      'and then they (4) ____ (sell) to builders. Many old houses in Jerusalem (5) ____ (build) with this stone hundreds of years ago.',
                 key_label='ماضٍ أم مضارع', key='1 is cut · 2 was cut · 3 are taken · 4 are sold · 5 were built'),
            dict(kind='list', title='Correct the verbs · صحّح الأفعال', en='Correct the verbs between brackets.',
                 ar='صحّح/ي الأفعالَ بين القوسين حسبَ القاعدة.',
                 items=['Olive oil (produce) ____ in many Palestinian villages.', 'This mosque (build) ____ in the twelfth century.',
                        'English (teach) ____ in all our schools.', 'The letters (send) ____ yesterday.',
                        'The new library (open) ____ by the mayor last week.', 'Our new school books (write) ____ by Palestinian experts in 2017.'],
                 key_label='صحّح الأفعال', key='1 is produced · 2 was built · 3 is taught · 4 were sent · 5 was opened · 6 were written'),
        ],
    ],
)

# ---- enrichment (2026-12): more reading and grammar questions + a writing task
UNIT['tf'].append(('Each piece of soap is stamped with the name of the factory.', 'T', ''))
UNIT['mcq'] = [
    ('What is Nablus soap made from?', ['olive oil', 'milk', 'sugar'], 'a'),
    ('How long is the mixture stirred?', ['for a few minutes', 'for several days', 'for a year'], 'b'),
    ('Today, the soap is sent all over the world by …', ['camel', 'lorry, ship and plane', 'bicycle'], 'b'),
]
UNIT['comp'] += [
    ('Why does the soap dry slowly in the towers?', 'Because air passes through the towers.'),
    ('Why do some factories use machines now?', 'Because machines work more efficiently.'),
]
UNIT['ref'] = [
    ('“which” in “which is produced by farmers” (paragraph 1): ____________', 'olive oil'),
    ('“it” in “Then it is poured onto the floor” (paragraph 2): ____________', 'the mixture'),
    ('“their” in “part of their identity” (paragraph 4): ____________', 'many Palestinians'),
]
UNIT['synant'] += [
    ('The opposite of “new” (paragraph 2): ____________', 'old'),
    ('The opposite of “short” (paragraph 3): ____________', 'tall'),
]
UNIT['gpages'][0].insert(0, dict(kind='list', title='Active or passive? · معلوم أم مجهول؟', en='Choose the correct form.',
    ar='اختر/ي الصيغةَ الصحيحة.', tight=True,
    items=['The soap (cuts / is cut) by hand.', 'Workers (cut / are cut) the soap by hand.',
           'The school (built / was built) in 2020.', 'Experts (wrote / were written) our new books.'],
    key_label='معلوم أم مجهول', key='1 is cut · 2 cut · 3 was built · 4 wrote'))
UNIT['gpages'][1].insert(1, dict(kind='rewrite', title='Make questions · كوّن أسئلة', en='Make questions in the passive.',
    ar='كوِّن/ي أسئلةً بالمبنيِّ للمجهول.',
    items=['Where / the soap / make?', 'When / this mosque / build?', 'What / olive oil / use for?'],
    key_label='كوّن أسئلة', key='1 Where is the soap made? · 2 When was this mosque built? · 3 What is olive oil used for?'))
UNIT['gpages'][1][-1]['items'] += ['Thousands of tourists (welcome) ____ to Bethlehem every year.', 'The old soap factory (close) ____ in 2005.']
UNIT['writing'] = dict(
    title='An email about a special place',
    goal_ar='زائرٌ أرسلَ إليك رسالةً يسألُ فيها عن مكانٍ مميّزٍ يزورُه في بلدتِك. اكتبْ له ردًّا من فقرتين عن مبنًى قديمٍ تعرفُه.',
    goal_en='A visitor has emailed you to ask about a special place to visit in your town. Write a reply in two paragraphs about an old building you know.',
    steps=[('Start: Dear …,', 'ابدأْ بالتحيّة: Dear …,'),
           ('Paragraph 1: Advise a place to visit. Say where it is and why it is special.', 'الفقرةُ الأولى: انصحْه بمكان، وقلْ أين يقعُ ولماذا هو مميّز.'),
           ('Paragraph 2: When was it built? What was it used for? What is it used for today? How can the visitor get there?',
            'الفقرةُ الثانية: متى بُني؟ وفيمَ استُعمِل؟ وفيمَ يُستعمَلُ اليوم؟ وكيف يصلُ إليه؟ (استعملِ المبنيَّ للمجهول)'),
           ('Finish: Best wishes, + your name.', 'الخاتمة: Best wishes ثمَّ اسمُك.')],
    useful=['I think you should visit …', 'It is special because …', 'It was built in …', 'It was used as …', 'Today, it is used as …', 'It is visited by …'],
    frame='To: ______________ &nbsp;&nbsp; Subject: Re: A special place to visit<br>Dear ______________,',
    prompt_en='Write your email (two paragraphs).', prompt_ar='اكتبْ رسالتَك (فقرتان).', lines=10)
