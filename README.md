# TalentLens AI

An AI-powered talent discovery platform built with Django and React. Find professionals using natural language, analyze career paths, and match resumes with AI intelligence.

## Features

- **Smart Profile Search** - Search professionals by name and company
- **AI Chat Search** - Natural language talent discovery
- **Company Insights Dashboard** - Visual analytics of talent distribution
- **AI Resume Matcher** - Upload resumes and find matching professionals
- **Skill Extraction** - AI extracts and categorizes skills from profiles
- **Semantic Search** - Vector-based intelligent matching

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 5 + Django REST Framework |
| Frontend | React 18 + Vite + Tailwind CSS |
| AI/ML | OpenAI GPT-4o-mini, Sentence Transformers |
| Vector DB | ChromaDB |
| Database | SQLite (dev) / PostgreSQL (prod) |

## Quick Start

### 1. Clone & Setup Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
```

### 2. Configure Environment

Create `.env` file in `backend/`:

```env
GOOGLE_API_KEY=your_google_api_key
GOOGLE_CSE_ID=your_custom_search_engine_id
OPENAI_API_KEY=your_openai_api_key
SECRET_KEY=your_django_secret_key
DEBUG=True
```

### 3. Run Backend

```bash
python manage.py runserver
```

### 4. Setup Frontend

```bash
cd frontend
npm install
npm run dev
```

### 5. Open App

Visit: http://localhost:5173

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/search/` | Search profiles (name, company params) |
| `GET /api/chat/` | AI chat search (query param) |
| `POST /api/match-resume/` | Match resume text |
| `GET /api/insights/dashboard/` | Company insights |

## Deployment

### Backend (Render)
1. Create `render.yaml` or use web service
2. Set environment variables
3. Build command: `pip install -r requirements.txt && python manage.py migrate`
4. Start command: `gunicorn config.wsgi:application`

### Frontend (Vercel)
1. Import GitHub repo
2. Root directory: `frontend`
3. Build command: `npm run build`
4. Output directory: `dist`

## Live Demo

- **Frontend**: [https://talentlens-ai.vercel.app](https://talentlens-ai.vercel.app) *(update after deployment)*
- **API Docs**: [https://talentlens-api.onrender.com/api/](https://talentlens-api.onrender.com/api/) *(update after deployment)*

## Project Structure

```
talentlens-ai/
├── backend/
│   ├── api/              # Core models & views
│   ├── ai_engine/        # AI integrations
│   ├── company_insights/ # Dashboard analytics
│   └── config/           # Django settings
└── frontend/
    ├── src/
    │   ├── components/   # Reusable UI
    │   ├── pages/        # Route pages
    │   └── services/     # API calls
    └── ...
```

## License

MIT

