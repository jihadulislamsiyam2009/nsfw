/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        dark: {
          bg: '#1e1e1e',
          sidebar: '#252526',
          header: '#3c3c3c',
          active: '#37373d',
          text: '#cccccc',
        }
      }
    },
  },
  plugins: [],
}
