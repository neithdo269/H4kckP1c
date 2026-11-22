# AGENTS.md — Mission & Architecture Context for AI Agents

Welcome to `2. H4kckP1c`. This file provides instant context and instructions for AI agents operating in this workspace.

## 🚀 Quick Overview
- **Repository**: Autonomous Cyber Ninja & Samurai AI Content Engine for X.com (@NeithOd_7).
- **Core Workflow**:
  1. AI Image & Caption Generation (5 daily themes: Tea, Coffee, Wudang Sword, Samurai Katana, Bagua Trigrams).
  2. Auto-Upload to Google Drive (`c1DKck4h`).
  3. Scheduled Posting to X.com (every 2.5 hours) with automatic Windows Wallpaper syncing.
  4. Silent background execution via Windows Task Scheduler and `start_silent.vbs`.

## 🤖 Image Generation Engine
- **Engine**: Free multi-model Pollinations API with zero authentication requirements.
- **Model Waterfall**: `flux` (Primary) -> `flux-realism` -> `flux-3d` -> `flux-anime` -> `default`.
- **Resolution**: 1024x1024, no watermark (`nologo=true`).
- **Archive Path**: `daily_archive/YYYY_MM_DD/`.

## 🛠️ Key CLI Commands
- Test Image Generation: `python daily_cyber_generator.py`
- Test Manual Posting (Single Post): `python x_poster.py --post-id 1`
- Test Wallpaper Switch: `python x_poster.py --set-wallpaper-id 1`
- Run 2.5-hour Scheduler in Background: `wscript start_silent.vbs`
- Manual Google Drive Upload: `python gdrive_uploader.py`

## 🔒 Security Conventions
- Do NOT expose or commit credentials (`.env`, `x_session.json`).
- Ensure all subprocess calls in `start_silent.vbs` and `x_poster.py` remain headless.
