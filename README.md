# AI Web Scraper

A simple full-stack app that takes a webpage URL, scrapes its main text content on the backend, and summarizes it using the free Google Gemini API.

**Live Link:** https://ai-web-scraper-pi.vercel.app/

## Tech Stack

- **Frontend:** HTML, CSS, Vanilla JavaScript (`templates/index.html`)
- **Backend:** Python + Flask (`app.py`)
- **Scraping:** `requests` + BeautifulSoup (`beautifulsoup4`)
- **AI:** Google Gemini API (`google-genai`)

## How to Run Locally

Flask serves both the frontend UI and the backend API (`/api/summarize`) together on one local server.

### 1. Clone the repository and install dependencies
```bash
git clone https://github.com/Harit-Acharya/ai-web-scraper.git
cd ai-web-scraper
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add your `.env` file
Create a `.env` file in the **root directory** of the project (`ai-web-scraper/.env`) and add your free API key from [Google AI Studio](https://aistudio.google.com/apikey):

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Start the server
```bash
python app.py
```

Open [http://localhost:8000](http://localhost:8000) in your browser:
- **Frontend UI:** `http://localhost:8000`
- **Backend API Endpoint:** `POST http://localhost:8000/api/summarize`
