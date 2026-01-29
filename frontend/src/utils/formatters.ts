import { formatISO } from 'date-fns'

export function nowISO() {
  return formatISO(new Date())
}
