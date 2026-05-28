# breathe-esg

A Django + React application for Environmental, Social, and Governance (ESG) analysis and reporting.

## Project Structure

```
breathe-esg/
├── backend/              ← Django project
│   ├── manage.py
│   ├── requirements.txt
│   ├── config/           ← Main Django project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   ├── core/             ← Main app
│   │   ├── models.py     ← Database models
│   │   ├── views.py      ← API views
│   │   ├── serializers.py ← DRF serializers
│   │   ├── urls.py
│   │   └── admin.py
│   └── db.sqlite3
│
├── frontend/             ← React app
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── App.js
│   │   └── index.js
│
├── docs/                 ← Documentation
│   ├── MODEL.md          ← Data model & schema
│   ├── DECISIONS.md      ← Architecture decisions
│   ├── TRADEOFFS.md      ← Design tradeoffs
│   └── SOURCES.md        ← References & sources
│
└── README.md
```

## Getting Started

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

API will be available at `http://localhost:8000/api/`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

Application will be available at `http://localhost:3000/`

## Development

### Backend Development
- Models are defined in `backend/core/models.py`
- API views in `backend/core/views.py`
- Serializers in `backend/core/serializers.py`
- Routes in `backend/core/urls.py`

### Frontend Development
- Components in `frontend/src/components/`
- Pages in `frontend/src/pages/`
- Main app logic in `frontend/src/App.js`

## Documentation

See the `docs/` folder for detailed information:
- **MODEL.md** - Database schema and data models
- **DECISIONS.md** - Architecture and design decisions
- **TRADEOFFS.md** - Design tradeoffs and alternatives
- **SOURCES.md** - References and external resources

## Features

- [ ] User authentication
- [ ] ESG data management
- [ ] Dashboard & reporting
- [ ] API endpoints
- [ ] Frontend UI

## License

[Add your license here]
