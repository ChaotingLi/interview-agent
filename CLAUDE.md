# CLAUDE.md

## Project Overview

**面试了么** — A desktop AI-powered mock interview application built with React + Tauri. Users select a job role (currently Java only), pick a knowledge category, and practice answering interview questions. The app provides voice input via Web Speech API and automated scoring/feedback.

## Tech Stack

- **Frontend**: React 19, TypeScript 6, Vite 8
- **Desktop shell**: Tauri 2 (Rust backend, `src-tauri/`)
- **Linting**: ESLint 10 with typescript-eslint
- **Styling**: Plain CSS (no framework)

## Commands

| Command | Description |
|---------|-------------|
| `npm run dev` | Start Vite dev server (binds to 0.0.0.0) |
| `npm run build` | Type-check then build for production |
| `npm run lint` | Run ESLint |
| `npm run preview` | Preview production build |
| `npm run tauri:dev` | Run as Tauri desktop app |
| `npm run tauri:build` | Build Tauri desktop app |

## Architecture

```
src/
  main.tsx                    # Entry point, renders <App />
  App.tsx                     # Root component, renders <InterviewPage />
  types/index.ts              # All TypeScript types/interfaces
  utils/dataLoader.ts         # Fetch interview data from /data/java/ JSON files
  hooks/useSpeechRecognition.ts  # Web Speech API hook (zh-CN, continuous)
  hooks/useAIScoring.ts       # Scoring logic (currently mock, planned Claude API integration)
  components/InterviewPage.tsx # Main UI: role select → category select → answering/learning → scoring → results
```

**State machine** (`InterviewState`): `role` → `category` → `answering` / `learning` → `scoring` → `scored`

## Data

- Interview questions are stored as JSON in `public/data/java/` (served at runtime) and `/data/java/` (source).
- Each category file contains a `Category` object with `questions[]` (question, answer, keywords).
- `summary.json` lists all categories with question counts.
- Data was crawled from javabetter.cn via `scripts/crawl_questions.py`.

## Key Patterns

- **Data loading**: Categories are fetched at app start; individual category data is loaded on-demand when a user starts a session.
- **Scoring**: Currently uses local keyword-matching logic in `useAIScoring.ts`. The hook is designed to be replaced with a real Claude API call — the `scoreAnswer` function signature is ready for the swap.
- **Voice input**: Uses browser-native `SpeechRecognition` API with `zh-CN` language. Continuous mode, interim results are filtered out — only final transcripts are appended.
- **Answer filtering**: `filterAnswer()` strips metadata blocks delimited by `---...---` from reference answers.

## Future Directions (as noted in code)

- Claude API integration to replace mock scoring
- Support for additional job roles (Python, Go, Frontend, Backend, Ops — all marked as `available: false`)
