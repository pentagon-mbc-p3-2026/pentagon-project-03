/** Presentation helpers for schema-v1 synthetic release candidates. */
export const DEFAULT_RANGE = Object.freeze({start: 2017, end: 2026});
export function filterChartRows(rows, range = DEFAULT_RANGE) {
  return rows.filter(row => row.year >= range.start && row.year <= range.end);
}
export function pointLabel(row) {
  return row.year + "년 · " + row.candidate_count.toLocaleString("ko-KR") + "건" +
    (row.partial_year ? " · 부분연도" : "");
}