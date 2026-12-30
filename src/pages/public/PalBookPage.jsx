import { useEffect, useMemo, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { motion, AnimatePresence } from 'framer-motion';
import { FiArrowLeft } from 'react-icons/fi';
import PageTransition from '../../components/common/PageTransition';
import LessonRow from '../../components/common/LessonRow';
import UnitReviewRow from '../../components/common/UnitReviewRow';
import LessonViewer from '../../components/common/LessonViewer';
import Loader from '../../components/common/Loader';
import EmptyState from '../../components/common/EmptyState';
import { getMergedLessons } from '../../data/lessonsService';
import { getUnitMeta } from '../../data/palbookMeta';
import { getUnitReview, getReviewUnits } from '../../data/unitReviews';
import useUrlState from '../../hooks/useUrlState';
import { GRADES } from '../../utils/constants';

const PalBookPage = () => {
  const { t } = useTranslation();
  const [lessons, setLessons] = useState([]);
  const [loading, setLoading] = useState(true);

  // Where the student is (grade → unit → lesson) lives in the URL, so every
  // step is its own history entry and the device Back button returns to the
  // unit instead of leaving PalBook for the home page.
  const { params, push, back } = useUrlState();
  const grade = params.get('grade') ? Number(params.get('grade')) : null;
  const unit = params.get('unit') ? Number(params.get('unit')) : null;
  const lessonId = params.get('lesson');

  // When a unit with book metadata is open, the hero shows that unit instead
  // of the generic PalBook title.
  const unitMeta = grade && unit ? getUnitMeta(grade, unit) : null;
  const unitReview = grade && unit ? getUnitReview(grade, unit) : null;

  useEffect(() => {
    (async () => {
      try {
        // Firestore + static curriculum lessons + repo-discovered, merged centrally
        const data = await getMergedLessons({ section: 'palbook' });
        setLessons(data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  // Available units for selected grade
  const unitsForGrade = useMemo(() => {
    if (!grade) return [];
    const units = new Set(
      lessons.filter((l) => Number(l.grade) === Number(grade)).map((l) => Number(l.unit))
    );
    // A unit whose review PDF is ready is listed even before its lessons are.
    getReviewUnits(grade).forEach((u) => units.add(Number(u)));
    return Array.from(units).sort((a, b) => a - b);
  }, [lessons, grade]);

  const lessonsForUnit = useMemo(() => {
    if (!grade || !unit) return [];
    return lessons
      .filter(
        (l) => Number(l.grade) === Number(grade) && Number(l.unit) === Number(unit)
      )
      .sort((a, b) => (Number(a.lesson) || 0) - (Number(b.lesson) || 0));
  }, [lessons, grade, unit]);

  const activeLesson = useMemo(
    () => (lessonId ? lessons.find((l) => String(l.id) === lessonId) || null : null),
    [lessons, lessonId]
  );

  const lessonsCountByGrade = (g) =>
    lessons.filter((l) => Number(l.grade) === Number(g)).length;

  return (
    <PageTransition className="max-w-7xl mx-auto px-4 py-10">
      <motion.div
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-10 text-center"
      >
        {unitMeta ? (
          <>
            <div className="text-sm font-extrabold uppercase tracking-[0.2em] text-secondary-600 dark:text-secondary-300">
              {t('palbook.unit')} {unit}
            </div>
            {/* Solid colour (no gradient): a gradient text-fill tints and flattens emoji */}
            <h1 className="text-4xl font-display font-extrabold text-slate-800 dark:text-white mt-1">
              <span aria-hidden="true">{unitMeta.emoji}</span>{' '}
              {unitMeta.title}{' '}
              <span aria-hidden="true">{unitMeta.emoji}</span>
            </h1>
            <p className="text-slate-600 dark:text-slate-300 mt-2">
              📖 {t('palbook.pages')} {unitMeta.pageStart}–{unitMeta.pageEnd}
            </p>
          </>
        ) : (
          <>
            <div className="relative overflow-hidden rounded-3xl shadow-kid">
              <img
                src="/palbook-hero.png"
                alt={t('palbook.title')}
                loading="eager"
                decoding="async"
                className="w-full h-auto block"
              />
            </div>
            <h1 className="sr-only">{t('palbook.title')}</h1>
            <p className="text-slate-600 dark:text-slate-300 mt-4">
              {t('palbook.subtitle')} • by T. Wad Refae
            </p>
          </>
        )}
      </motion.div>

      {/* Breadcrumbs */}
      {(grade || unit) && (
        <div className="flex items-center gap-2 mb-6 text-sm">
          <button
            onClick={() => push({})}
            className="px-3 py-1.5 rounded-lg bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700"
          >
            🇵🇸 PalBook Live
          </button>
          {grade && (
            <>
              <span className="text-slate-400">/</span>
              <button
                onClick={() => push({ grade })}
                className="px-3 py-1.5 rounded-lg bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700"
              >
                {t('palbook.grade')} {grade}
              </button>
            </>
          )}
          {unit && (
            <>
              <span className="text-slate-400">/</span>
              <span className="px-3 py-1.5 rounded-lg bg-secondary-100 text-secondary-700 font-semibold">
                {t('palbook.unit')} {unit}
              </span>
            </>
          )}
        </div>
      )}

      {loading ? (
        <Loader />
      ) : (
        <AnimatePresence mode="wait">
          {/* Grade selection */}
          {!grade && (
            <motion.div
              key="grades"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
            >
              <h2 className="text-2xl font-bold text-slate-800 dark:text-white mb-6 text-center">
                {t('palbook.selectGrade')}
              </h2>
              <div className="flex flex-wrap justify-center gap-4">
                {GRADES.map((g, i) => {
                  const count = lessonsCountByGrade(g);
                  return (
                    <motion.button
                      key={g}
                      initial={{ opacity: 0, scale: 0.9 }}
                      animate={{ opacity: 1, scale: 1 }}
                      transition={{ delay: i * 0.05 }}
                      whileHover={{ y: -8, scale: 1.05 }}
                      whileTap={{ scale: 0.95 }}
                      onClick={() => push({ grade: g })}
                      className={`${i % 2 === 0 ? 'g-blue' : 'g-olive'} w-36 sm:w-40 aspect-square rounded-3xl shadow-kid flex flex-col items-center justify-center font-extrabold relative overflow-hidden`}
                    >
                      <div className="absolute inset-0 bg-gradient-to-br from-white/10 to-transparent" />
                      <div className="text-4xl mb-1 relative">📚</div>
                      <div className="text-xs uppercase tracking-wider opacity-80 relative">
                        {t('palbook.grade')}
                      </div>
                      <div className="text-4xl relative">{g}</div>
                      <div className="text-xs mt-1 px-2 py-0.5 rounded-full bg-black/10 dark:bg-white/15 backdrop-blur relative">
                        {count} lessons
                      </div>
                    </motion.button>
                  );
                })}
              </div>
            </motion.div>
          )}

          {/* Unit selection */}
          {grade && !unit && (
            <motion.div
              key="units"
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -20 }}
            >
              <h2 className="text-2xl font-bold text-slate-800 dark:text-white mb-6 text-center">
                {t('palbook.selectUnit')} • {t('palbook.grade')} {grade}
              </h2>
              {unitsForGrade.length === 0 ? (
                <EmptyState
                  emoji="📭"
                  title={t('palbook.noUnits')}
                  action={
                    <button onClick={() => push({})} className="btn-primary">
                      <FiArrowLeft className="rtl-flip" /> {t('common.back')}
                    </button>
                  }
                />
              ) : (
                <div className="flex flex-wrap justify-center gap-4">
                  {unitsForGrade.map((u, i) => {
                    const count = lessons.filter(
                      (l) => Number(l.grade) === grade && Number(l.unit) === u
                    ).length;
                    const grad = i % 2 === 0 ? 'g-blue' : 'g-olive';
                    return (
                      <motion.button
                        key={u}
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: i * 0.05 }}
                        whileHover={{ y: -6, scale: 1.03 }}
                        whileTap={{ scale: 0.97 }}
                        onClick={() => push({ grade, unit: u })}
                        className={`${grad} w-44 p-6 rounded-3xl shadow-kid text-start`}
                      >
                        <div className="text-4xl mb-2">📖</div>
                        <div className="text-xs uppercase tracking-wider opacity-80">
                          {t('palbook.unit')}
                        </div>
                        <div className="text-3xl font-extrabold">{u}</div>
                        <div className="text-xs mt-2 px-2 py-0.5 rounded-full bg-black/10 dark:bg-white/15 backdrop-blur inline-block">
                          {count > 0 ? `${count} lessons` : `📝 ${t('palbook.unitReview')}`}
                        </div>
                      </motion.button>
                    );
                  })}
                </div>
              )}
            </motion.div>
          )}

          {/* Lessons */}
          {grade && unit && (
            <motion.div
              key="lessons"
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -20 }}
            >
              {/* The hero above carries the unit name; this keeps it in view
                  right over the cards, compactly, while the list is scrolled. */}
              <div className="mb-6 flex justify-center">
                <h2 className="inline-flex flex-wrap items-center justify-center gap-x-2 gap-y-1 rounded-full bg-white/70 dark:bg-slate-800/70 px-4 py-2 text-center text-sm font-bold text-slate-700 dark:text-slate-200 shadow-sm">
                  {unitMeta ? (
                    <span className="text-base">
                      <span aria-hidden="true">{unitMeta.emoji}</span> {unitMeta.title}
                    </span>
                  ) : (
                    <span className="text-base">{t('palbook.selectLesson')}</span>
                  )}
                  <span className="font-semibold text-slate-500 dark:text-slate-400">
                    {t('palbook.grade')} {grade} • {t('palbook.unit')} {unit}
                    {unitMeta ? ` • ${t('palbook.pages')} ${unitMeta.pageStart}–${unitMeta.pageEnd}` : ''}
                  </span>
                </h2>
              </div>
              {lessonsForUnit.length === 0 && !unitReview ? (
                <EmptyState emoji="📭" title={t('palbook.noLessons')} />
              ) : (
                <div className="max-w-3xl mx-auto flex flex-col gap-2.5">
                  {lessonsForUnit.map((l, i) => (
                    <LessonRow
                      key={l.id}
                      lesson={l}
                      index={i}
                      onOpen={(l) => push({ grade, unit, lesson: l.id })}
                    />
                  ))}
                  {unitReview && (
                    <UnitReviewRow review={unitReview} unit={unit} index={lessonsForUnit.length} />
                  )}
                </div>
              )}
            </motion.div>
          )}
        </AnimatePresence>
      )}

      {activeLesson && (
        <LessonViewer
          lesson={activeLesson}
          onClose={() => back({ grade, unit })}
        />
      )}
    </PageTransition>
  );
};

export default PalBookPage;
