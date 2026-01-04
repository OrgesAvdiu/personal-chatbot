# Personal Chatbot - Orges Avdiu

A full-stack chatbot application that answers questions about Orges Avdiu using RAG (Retrieval Augmented Generation) with OpenAI, Django backend, Next.js frontend, and PostgreSQL with pgvector for semantic search.

## Features

- 🤖 AI-powered chatbot using OpenAI GPT-4o-mini
- 🔍 Semantic search with embeddings and pgvector
- 💬 Real-time chat interface
- 📚 RAG (Retrieval Augmented Generation) for accurate responses
- 🎨 Modern UI with Next.js and Tailwind CSS
- 🗄️ PostgreSQL database with vector support

## Tech Stack

### Backend
- Python 3.11+
- Django 5.0
- Django REST Framework
- PostgreSQL with pgvector extension
- OpenAI API

### Frontend
- Next.js 14
- React 18
- TypeScript
- Tailwind CSS
- Axios

## Prerequisites

Before you begin, ensure you have installed:

- Python 3.11 or higher
- Node.js 18 or higher
- PostgreSQL 14 or higher
- Git

## Setup Instructions

### 1. Clone the Repository

```bash
cd Desktop
git clone <your-repo-url>
cd personal-chatbot
```

### 2. Database Setup

1. Install PostgreSQL if you haven't already

2. Install pgvector extension:

```bash
# On Windows with PostgreSQL installed via installer:
# Download pgvector from https://github.com/pgvector/pgvector/releases
# Or use pre-built binaries
```

3. Create the database:

```sql
-- Connect to PostgreSQL
psql -U postgres

-- Create database
CREATE DATABASE "personal-assistant";

-- Connect to the database
\c personal-assistant

-- Enable pgvector extension
CREATE EXTENSION vector;
```

### 3. Backend Setup

1. Navigate to the backend directory:

```bash
cd backend
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

```bash
# Windows
.\venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Update the `.env` file in the root directory with your database credentials:

```env
DB_NAME=personal-assistant
DB_USER=postgres
DB_PASSWORD=your-postgres-password
DB_HOST=localhost
DB_PORT=5432
OPENAI_API_KEY=your-openai-api-key
```

6. Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

7. Create a superuser (optional):

```bash
python manage.py createsuperuser
```

8. Initialize the database with embeddings:

```bash
# Start the server first
python manage.py runserver

# In another terminal, run:
curl -X POST http://localhost:8000/api/initialize/
```

Or use a tool like Postman to send a POST request to `http://localhost:8000/api/initialize/`

### 4. Frontend Setup

1. Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

2. Install dependencies:

```bash
npm install
```

3. Start the development server:

```bash
npm run dev
```

### 5. Running the Application

1. Make sure PostgreSQL is running

2. Start the Django backend (in the backend directory with venv activated):

```bash
python manage.py runserver
```

The backend will run on `http://localhost:8000`

3. Start the Next.js frontend (in the frontend directory):

```bash
npm run dev
```

The frontend will run on `http://localhost:3000`

4. Open your browser and navigate to `http://localhost:3000`

## Usage

1. Once the application is running, open `http://localhost:3000` in your browser

2. The chatbot interface will greet you

3. Type questions about Orges Avdiu in the input field, such as:
   - "What is Orges's email?"
   - "Where does Orges work?"
   - "What programming languages does Orges know?"
   - "Tell me about Orges's education"
   - "What projects has Orges worked on?"

4. The chatbot will use semantic search to find relevant information and generate accurate responses

## API Endpoints

### Chat
- **POST** `/api/chat/`
  - Body: `{ "message": "Your question here" }`
  - Response: `{ "message": "Bot response", "conversation_id": 1 }`

### Initialize Data
- **POST** `/api/initialize/`
  - Initializes the database with embeddings from `personal_info.txt`
  - Response: `{ "message": "Data initialized successfully", "documents_created": 10 }`

### Conversation History
- **GET** `/api/conversations/`
  - Returns the last 20 conversations

## Project Structure

```
personal-chatbot/
├── backend/
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── chatbot/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── services.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   └── app/
│   │       ├── layout.tsx
│   │       ├── page.tsx
│   │       └── globals.css
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   └── next.config.js
├── personal_info.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## How It Works

1. **Data Ingestion**: The `personal_info.txt` file is chunked into smaller pieces with overlap

2. **Embedding Generation**: Each chunk is converted to a vector embedding using OpenAI's `text-embedding-3-small` model

3. **Storage**: Embeddings are stored in PostgreSQL with the pgvector extension

4. **Query Processing**: When a user asks a question:
   - The question is converted to an embedding
   - Vector similarity search finds the most relevant chunks
   - Relevant context is sent to GPT-4o-mini along with the question
   - The model generates a response based on the context

5. **Response**: The chatbot returns a natural, conversational answer

## Troubleshooting

### PostgreSQL Connection Issues
- Ensure PostgreSQL is running: `pg_ctl status`
- Check credentials in `.env` file
- Verify database exists: `psql -U postgres -l`

### pgvector Extension Not Found
- Install pgvector extension in PostgreSQL
- Run `CREATE EXTENSION vector;` in your database

### OpenAI API Errors
- Verify your API key is correct in `.env`
- Check your OpenAI account has available credits

### Frontend Can't Connect to Backend
- Ensure backend is running on port 8000
- Check CORS settings in Django settings
- Verify the API URL in frontend code

## Future Enhancements

- [ ] Add user authentication
- [ ] Implement conversation memory
- [ ] Add file upload for dynamic information updates
- [ ] Deploy to production
- [ ] Add conversation export functionality
- [ ] Implement real-time streaming responses

## License

This project is for personal use.

## Contact

For questions or support, contact Orges Avdiu at orgesiav@gmail.com
