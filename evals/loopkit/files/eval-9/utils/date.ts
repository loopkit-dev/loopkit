import moment from 'moment';

export function formatDay(d: Date): string {
  return moment(d).format('YYYY-MM-DD');
}

export function addBusinessDays(d: Date, n: number): Date {
  const m = moment(d);
  let added = 0;
  while (added < n) {
    m.add(1, 'day');
    if (m.isoWeekday() < 6) added++;
  }
  return m.toDate();
}

export function isSameMonth(a: Date, b: Date): boolean {
  return moment(a).isSame(b, 'month');
}
