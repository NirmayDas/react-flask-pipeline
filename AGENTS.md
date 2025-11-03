# Repository Guidelines

## Project Structure & Module Organization
- `hw4-react/` — Create React App for the assignment. Source in `src/` (entry: `src/index.js`), static assets in `public/`. Components use PascalCase files (e.g., `src/ProjectCard.js`).
- `nirmaydas.github.io/` — Static site assets (unrelated to the React build).
- `EE461L HW4_Fa24.pdf` — Assignment reference; do not modify.
- `nirmay-das-hw4-react.zip` — Archive of the React project; do not edit.

## Build, Test, and Development Commands
Run all commands inside `hw4-react/`:
- `npm install` — Install dependencies from `package-lock.json`.
- `npm start` — Start dev server at `http://localhost:3000/` with live reload and ESLint checks.
- `npm test` — Run Jest in watch mode with React Testing Library.
- `npm run build` — Create production build in `hw4-react/build`.

## Coding Style & Naming Conventions
- Language: React 19 with MUI 7; functional components and hooks preferred.
- Indentation: 2 spaces; include semicolons; prefer double quotes in JS/JSX (matches current code).
- Naming: Components PascalCase (`ProjectCard`), variables/functions camelCase, files for components PascalCase (`ProjectCard.js`).
- Linting: CRA ESLint config (`react-app`). Fix warnings before committing.

## Testing Guidelines
- Frameworks: Jest + React Testing Library.
- Test files: place alongside code as `*.test.js` (e.g., `src/ProjectCard.test.js`).
- Run: `npm test` (interactive). For one-off CI style: `set CI=true && npm test -- --watchAll=false` (Windows PowerShell: `$env:CI='true'; npm test -- --watchAll=false`).

## Commit & Pull Request Guidelines
- Commits: imperative, present tense; concise subject (<72 chars). Use a scoped prefix when helpful: `hw4-react: add ProjectCard interactions` or `site: tweak stylesheet`.
- Before PR: run `npm test`, ensure build passes, and limit changes to relevant files (avoid unrelated formatting/lockfile churn).
- PR description: include what/why, testing steps, and screenshots/GIFs for UI changes.

## Security & Configuration Tips
- Do not commit secrets or environment-specific credentials (none expected for CRA).
- Do not commit `node_modules/` or `hw4-react/build/` outputs.
- Recommended: Node.js 18+ LTS. For CI, prefer `npm ci` for reproducible installs.

