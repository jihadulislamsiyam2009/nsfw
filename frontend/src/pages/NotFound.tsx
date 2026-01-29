import { Link } from 'react-router-dom'

export function NotFound() {
  return (
    <div className="flex h-full flex-col items-center justify-center gap-2">
      <div className="text-lg font-semibold">404</div>
      <Link className="text-indigo-400 hover:underline" to="/">
        Go home
      </Link>
    </div>
  )
}
