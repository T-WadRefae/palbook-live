import { motion } from 'framer-motion';
import { useTranslation } from 'react-i18next';
import { FiDownload } from 'react-icons/fi';

// The unit review PDF, listed after the unit's last lesson. Opens the PDF in a
// new tab (PDFs don't render inside the lesson viewer's iframe on phones).
const UnitReviewRow = ({ review, unit, index = 0 }) => {
  const { t, i18n } = useTranslation();
  const isAr = i18n.language === 'ar';

  return (
    <motion.a
      href={review.pdf}
      target="_blank"
      rel="noopener noreferrer"
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.04 }}
      whileHover={{ x: isAr ? -4 : 4 }}
      className="group flex items-center gap-3 sm:gap-4 rounded-2xl shadow-soft hover:shadow-kid border-2 border-dashed border-amber-400/80 bg-amber-50/90 dark:bg-amber-900/20 px-3 py-3 sm:px-4 transition-all duration-200"
    >
      <div className="shrink-0 w-12 h-12 sm:w-14 sm:h-14 rounded-xl bg-white/90 dark:bg-slate-900/40 flex items-center justify-center text-xl sm:text-2xl shadow-kid group-hover:scale-105 transition-transform duration-200">
        📝
      </div>
      <div className="min-w-0 flex-1">
        <h3 className="text-sm sm:text-base font-bold text-slate-800 dark:text-white truncate">
          {t('palbook.unitReview')} · {t('palbook.unit')} {unit}
        </h3>
        <p className="text-xs text-slate-600 dark:text-slate-300 line-clamp-1 mt-0.5">
          {t('palbook.unitReviewSub')}
        </p>
      </div>
      <span className="shrink-0 inline-flex items-center justify-center gap-1.5 rounded-xl bg-gradient-to-r from-amber-500 to-amber-600 text-white font-semibold text-sm shadow-soft group-hover:shadow-kid transition-all w-10 h-10 sm:w-auto sm:h-auto sm:px-4 sm:py-2">
        <FiDownload size={18} />
        <span className="hidden sm:inline">{t('palbook.openPdf')}</span>
      </span>
    </motion.a>
  );
};

export default UnitReviewRow;
