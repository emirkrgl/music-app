# Music App (Desktop Music Player)

A desktop music player built with **PyQt5** and **MongoDB** — inspired by Spotify's desktop client, built from scratch to learn GUI development, media playback, and database integration.

> This is an early-stage, functional prototype. The core player, playlist system, and login flow all work — but the UI, architecture, and feature set are actively evolving. See the [Roadmap](#-roadmap--planned-improvements) for where this is heading.

---

## ✨ Features

- 🎵 **Local audio playback** — load and play `.mp3`, `.ogg`, `.m4a`, `.wma`, `.aac`, `.amr` files from your device
- 📃 **Playlist management** — create, delete, and add songs to custom playlists (right-click context menu to add a song to a playlist)
- 🔍 **Live search** — filter your song library as you type
- 🔀 **Shuffle & sequential playback** — shuffle, next/previous track controls
- 🎚️ **Volume control & mute toggle**
- ⏱️ **Seek bar** — click or drag to jump to any point in a track, with live elapsed-time display
- 🗑️ **Song deletion** — remove tracks from your library (auto-stops playback if the deleted track is currently playing)
- 👤 **User accounts** — login & signup flow (`auth.py`, `login.ui`, `signup.ui`)
- 🛠️ **Admin panel** — separate admin interface (`admin_panel.py`, `admin.ui`)
- 🎨 **Custom styling** — Spotify-inspired dark theme via `style.qss`
- 🗄️ **MongoDB-backed storage** — songs and playlists are persisted in a local MongoDB database

---


## 🧱 Tech Stack

| Layer | Technology |
|---|---|
| GUI | PyQt5 (Qt Designer `.ui` files + custom `.qss` styling) |
| Media playback | PyQt5 `QMediaPlayer` / `QMediaPlaylist` |
| Database | MongoDB (via `pymongo`) |
| Language | Python |

---

## 📂 Project Structure

```
music-app/
├── main.py            # Application entry point & main window logic
├── arayuzson.py        # Compiled main window UI (from arayuz.ui)
├── auth.py             # Login / signup logic
├── admin_panel.py       # Admin panel logic
├── database.py         # MongoDB data access layer (songs & playlists)
├── arayuz.ui            # Qt Designer file — main window layout
├── login.ui             # Qt Designer file — login screen layout
├── signup.ui            # Qt Designer file — signup screen layout
├── admin.ui             # Qt Designer file — admin panel layout
├── style.qss            # Custom dark theme stylesheet
└── icons/                # UI icons
```

---

## ⚙️ Requirements

```bash
pip install PyQt5 pymongo
```

You'll also need **MongoDB** running locally (default connection: `mongodb://localhost:27017/`). The easiest way to get started is with [MongoDB Community Server](https://www.mongodb.com/try/download/community) or a Docker container:

```bash
docker run -d -p 27017:27017 --name music-app-db mongo
```

---

## ▶️ Usage

```bash
python main.py
```

1. Sign up / log in through the login screen
2. Use **"Add Files"** to load local audio files into your library
3. Double-click a track to play it, or use the playback controls (play/pause, next, previous, shuffle)
4. Right-click any track to add it to a playlist
5. Use the search bar to quickly filter your library

---

## 🗺️ Roadmap / Planned Improvements

This project is intentionally being built incrementally — each stage below is a deliberate next step in the learning process, not just a wishlist:

- [ ] **Backend API layer** — expose song/playlist management through a REST API (likely FastAPI) instead of talking to MongoDB directly from the UI, to properly separate frontend and backend concerns
- [ ] **AI features** — smart playlist generation, mood-based recommendations, and/or natural-language search ("play something upbeat") powered by an LLM
- [ ] **Port to C# / .NET** — rebuild the desktop client in C# (likely WPF or .NET MAUI) once the Python version's feature set stabilizes, to learn a compiled, statically-typed GUI stack
- [ ] **Streaming support** — move beyond local files toward a proper streaming architecture
- [ ] **Better UI/UX** — refine the interface toward a more polished, Spotify-like experience (album art, animations, mini-player mode)
- [ ] **Password hashing / proper auth security** — ensure `auth.py` follows secure credential storage practices
- [ ] **Cross-platform packaging** — bundle into a standalone installable app (e.g. via PyInstaller)

---

## 🙋 About this project

This is one of several hands-on projects built as part of a self-directed programming journey — learning by building real,
working software rather than only following tutorials.
The long-term plan is to evolve this from a local PyQt5 prototype into a full client-server application: 
a proper backend API, AI-assisted features, and eventually a native C#/.NET desktop client.

**The project is not yet complete; if you have any suggestions, please get in touch.**

