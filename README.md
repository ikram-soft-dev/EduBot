# AI Chatbot with Memory

A Flask-based AI chatbot that uses LangChain for conversation memory and OpenAI-compatible API for responses.

## Features

- Persistent conversation memory per session
- Web-based chat interface
- AI tutor functionality
- Session management
- Responsive design

## Project Structure

```
chatbot/
├── src/
│   ├── blueprints/          # Flask blueprints
│   ├── model/              # AI model and memory logic
│   ├── services/           # Business logic services
│   └── config.py           # Configuration settings
├── static/                 # CSS and JavaScript files
├── templates/              # HTML templates
├── data/                   # Session data storage
├── app.py                  # Main Flask application
└── requirements.txt        # Python dependencies
```

## Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd chatbot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys and configuration
```

5. Run the application:
```bash
python app.py
```

## Usage

1. Open your browser and navigate to `http://localhost:5000`
2. Start chatting with the AI tutor
3. The bot will remember your conversation within each session

## Configuration

Edit the `.env` file to configure:
- API endpoints
- API keys
- Model settings
- Server configuration

## Dependencies

- Flask - Web framework
- LangChain - AI conversation framework
- OpenAI - AI model integration

## License

This project is licensed under the MIT License.