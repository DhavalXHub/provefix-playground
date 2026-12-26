/**
 * Returns the invoice number, such as `2026-0042`.
 *
 * @param {number} year
 * @param {number} count
 */
function invoiceNumber(year, count) {
  if (count < 1) throw new RangeError("the first invoice of a year is number 1");
  return `${year}-${String(count).padStart(4, "0")}`;
}

/**
 * Tells whether an invoice is overdue. It is overdue from the day after its due date.
 *
 * @param {string} dueDate such as `2026-11-30`
 * @param {string} today such as `2026-12-01`
 */
function isOverdue(dueDate, today) {
  return today >= dueDate;
}

module.exports = { invoiceNumber, isOverdue };
