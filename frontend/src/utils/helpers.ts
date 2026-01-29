export function classNames(...parts: Array<string | undefined | null | false>) {
  return parts.filter(Boolean).join(' ')
}

export function debounce<T extends (...args: any[]) => void>(fn: T, waitMs: number) {
  let timeout: number | undefined
  return (...args: Parameters<T>) => {
    window.clearTimeout(timeout)
    timeout = window.setTimeout(() => fn(...args), waitMs)
  }
}
