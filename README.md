# React Native (Expo) + Node.js/Express + Google Cloud TTS

This project is a cross-platform language speaker app. The frontend (React Native with Expo) lets users select a language and sends text to a backend (Node.js/Express), which uses Google Cloud Text-to-Speech to generate audio in the selected language.

## Features
- Select from 100+ languages
- Text-to-Speech powered by Google Cloud
- Dynamic language support

## How to Run
1. Start the backend server (Node.js/Express)
2. Start the Expo app (React Native)
3. Select a language and speak text

---

**Note:** You need a Google Cloud API key for Text-to-Speech. Add it to your backend `.env` file as `GOOGLE_API_KEY`.
