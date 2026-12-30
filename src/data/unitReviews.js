// Printable unit reviews (مراجعة الوحدة) — one PDF per unit, shown under the
// unit's lessons, after the last one. Built from /worksheets/unit_reviews/ with
// worksheets/build_unit_reviews.py and served from /public/worksheets/unit-reviews.
// To publish a new unit's review: build + export it, then add the unit number here.
const REVIEW_UNITS = {
  5: [1, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17],
  6: [1, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17],
  7: [1, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17],
  8: [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13],
  9: [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13],
};

export const getUnitReview = (grade, unit) => {
  const g = Number(grade);
  const u = Number(unit);
  if (!(REVIEW_UNITS[g] || []).includes(u)) return null;
  const base = `/worksheets/unit-reviews/g${g}-u${u}-review`;
  return { pdf: `${base}.pdf`, html: `${base}.html` };
};

// Units of a grade that have a review PDF (listed even before their lessons exist).
export const getReviewUnits = (grade) => REVIEW_UNITS[Number(grade)] || [];
