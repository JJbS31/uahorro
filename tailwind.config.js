/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{html,js}",
    "./static/**/*.{html,js}"
  ],
  theme: {
    extend: {
      colors: {
        primary: '#65a89f',
        accent: '#e8a87c',
      }
    },
  },
  plugins: [],
}
