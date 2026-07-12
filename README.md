# CineBot — Movie-Only AI Agent

CineBot is a conversational AI assistant designed exclusively for movie-related discussions. It provides accurate and up-to-date information by retrieving live movie data from the TMDB API instead of relying on guesses.

## Setup

### 1. Get a TMDB API Key (Free)

- Create an account at https://www.themoviedb.org
- Go to **Settings → API**
- Select **Request an API Key**
- Choose the **Developer** option
- Copy your API key

### 2. Get a Gemini API Key (Free)

- Visit https://aistudio.google.com/app/apikey
- Sign in with your Google account
- Click **Create API Key**
- Copy your API key

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables

#### Windows PowerShell

```powershell
$env:TMDB_API_KEY="your_tmdb_api_key"
$env:GEMINI_API_KEY="your_gemini_api_key"
```

#### macOS / Linux

```bash
export TMDB_API_KEY="your_tmdb_api_key"
export GEMINI_API_KEY="your_gemini_api_key"
```

## Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://localhost:5000
```

## How It Works

1. Enter any movie-related question in the chat.
2. The AI determines whether live movie data is required.
3. If needed, it retrieves information from the TMDB API, including:
   - Movie title
   - Release year
   - Plot summary
   - Rating
   - Genres
4. The AI generates a natural, conversational response based on the retrieved data.
5. If the conversation moves away from movies, the assistant politely redirects it back to movie-related topics.

## Project Structure

- `app.py` — Flask backend, AI agent logic, and TMDB API integration.
- `templates/index.html` — Movie-themed chat interface.
- `requirements.txt` — Python project dependencies.

## Technologies Used

- Python
- Flask
- Google Gemini API
- TMDB API
- HTML
- CSS
- JavaScript

## Author

**Abeera Khurram**
