// Static games — served from palbook-lessons GitHub Pages.
// These appear in the Games section without needing Firestore documents.
// The teacher can override any entry by uploading a Firestore game with
// the same slug as the id.

const BASE = 'https://t-wadrefae.github.io/palbook-lessons/games';

export const GAMES = [
  {
    id: 'game-spelling-bee',
    title: 'Spelling Bee 🐝',
    titleAr: 'نحلة التهجئة',
    description:
      'A listening spelling game: hear the word, then spell it. Curriculum-tied word banks for Grades 5–9, Arabic hints, three help levels, and a honey/hive theme with sparkle and confetti rewards.',
    thumbnail: '🐝',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/SpellingBee.html`,
    static: true,
  },
  {
    id: 'game-word-bomber',
    title: 'Word Bomber 💣',
    titleAr: 'مُفجِّر الكلمات',
    description:
      'A Bomberman-style maze: drop bombs to blow up crates and uncover hidden coins. Each coin opens a vocabulary question — meaning, synonym or antonym — from a 400-word bank. Difficulty levels, sound and visual effects.',
    thumbnail: '💣',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/WordBomber.html`,
    static: true,
  },
  {
    id: 'game-hopscotch',
    title: 'Hopscotch English 🪨',
    titleAr: 'لعبة الحجلة بالإنجليزية',
    thumbnail: '🪨',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/HopscotchEnglish.html`,
    static: true,
  },
  {
    id: 'game-jungle-treasure-hunt',
    title: 'Jungle Treasure Hunt 🌴',
    titleAr: 'البحث عن كنز الغابة',
    thumbnail: '🌴',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/JungleTreasureHunt.html`,
    static: true,
  },
  {
    id: 'game-palestine-memory',
    title: 'Palestine Memory Game 🇵🇸',
    titleAr: 'لعبة الذاكرة: معالم فلسطين',
    description: 'A memory game about places in Palestine.',
    thumbnail: '🇵🇸',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/PalestineLandmarks.html`,
    static: true,
  },
  {
    id: 'game-vocab-maze',
    title: 'Vocab Maze 🧩',
    titleAr: 'متاهة المفردات',
    description: 'A vocabulary maze for Grade 8.',
    thumbnail: '🧩',
    section: 'games',
    grades: [8],
    fileUrl: `${BASE}/VocabMaze.html`,
    static: true,
  },
  {
    id: 'game-synonym-antonym-battle',
    title: 'Synonym & Antonym Battle ⚔️',
    titleAr: 'معركة المرادفات والأضداد',
    description: 'Battle with synonyms and antonyms.',
    thumbnail: '⚔️',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/synonym_antonym_battle_mobile.html`,
    static: true,
  },
  {
    id: 'game-word-race',
    title: 'Word Race ⚡',
    titleAr: 'سباق الكلمات',
    thumbnail: '⚡',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/word_race_mobile.html`,
    static: true,
  },
  {
    id: 'game-verb-express',
    title: 'Verb Express 🚂',
    titleAr: 'قطار الأفعال',
    description:
      'The train pulls into a station and a cloud comes down carrying a verb in its base form. Write the past simple and the train sets off for the next station. Pick your grade (5 to 8) and every journey draws ten random verbs from it — five regular and five irregular. Arabic meanings on every cloud, a hint button, and a shared online leaderboard per grade: every player who types a name appears in Scores.',
    thumbnail: '🚂',
    section: 'games',
    grades: [5, 6, 7, 8],
    fileUrl: `${BASE}/VerbExpress.html`,
    static: true,
  },
  {
    id: 'game-which-word-first',
    title: 'Which Word Comes First? 🌉',
    titleAr: 'أيُّ كلمةٍ أوّلًا؟',
    description:
      'A climber crosses a mountain bridge one plank at a time. Put four words in alphabetical order and each correct choice locks a plank into place. Three levels: different first letters, then the same first letter, then the same first two letters. Tap a word to hear it, with an alphabet rail to help and stars for a clean run.',
    thumbnail: '🌉',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: `${BASE}/WhichWordFirst.html`,
    static: true,
  },
  // Served from this site (public/games/english-heist), and also opens on its
  // own at /games/english-heist for the classroom projector.
  {
    id: 'game-english-heist',
    title: 'The English Heist 🔐',
    titleAr: 'عمليّة: افتح أبواب الإنجليزية',
    description:
      'A whole-class mission for the projector: five sealed rooms — listening, vocabulary, grammar, reading and a mixed final escape. Solve the locks, collect five keys and open the vault. The teacher can edit the questions, the time and the missions.',
    thumbnail: '🔐',
    section: 'games',
    grades: [5, 6, 7, 8, 9],
    fileUrl: '/games/english-heist/index.html',
    fullAccess: true, // has its own fullscreen, print and download buttons
    static: true,
  },
];
