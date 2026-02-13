# 📝 AI Summarizer Agent

An intelligent text summarization application powered by Google Gemini API and integrated with AgentOps for monitoring.

## Features

- 🤖 **Powered by Google Gemini Pro** - Advanced AI summarization
- 🌐 **Web Interface** - Beautiful Streamlit-based UI
- 💻 **CLI Support** - Command-line interface for quick summaries
- 📊 **Performance Tracking** - Real-time latency metrics
- 🔍 **AgentOps Integration** - Monitor and track agent performance

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- AgentOps API key (optional)

## Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Keys:**
   
   Open the `.env` file and update it with your API keys:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   AGENTOPS_API_KEY=your_agentops_api_key_here
   ```

   **To get a Gemini API key:**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Sign in with your Google account
   - Create a new API key
   - Copy and paste it into the `.env` file

## Usage

### Web Interface (Recommended)

Run the Streamlit web application:

```bash
streamlit run streamlit_app.py
```

This will open a browser window with the web interface where you can:
- Enter text in the text area
- Click "Summarize" or press Ctrl+Enter to generate a summary
- View the summary along with performance metrics
- Clear the input to start over

### Command Line Interface

Run the CLI version:

```bash
python app.py
```

Follow the prompts to:
1. Enter a session ID (optional)
2. Paste or type the text you want to summarize
3. View the generated summary and latency

## Project Structure

```
Summarizing-agent/
├── streamlit_app.py      # Web interface (Streamlit)
├── app.py                # CLI interface
├── requirements.txt      # Python dependencies
├── .env                  # API keys configuration
├── README.md            # This file
└── agentops.log         # AgentOps logs
```

## Dependencies

- `google-generativeai` - Google Gemini API client
- `agentops` - Agent monitoring and tracking
- `python-dotenv` - Environment variable management
- `streamlit` - Web interface framework

## Configuration

### Environment Variables

- `GEMINI_API_KEY` - Your Google Gemini API key (required)
- `AGENTOPS_API_KEY` - Your AgentOps API key (optional)

### Gemini Model

The application uses the `gemini-pro` model by default. You can modify this in the code if needed.

## Troubleshooting

### "Import could not be resolved" errors in VSCode

These are just linting warnings. Install the packages to resolve:
```bash
pip install -r requirements.txt
```

### "API key not configured" error

Make sure you've updated the `.env` file with your actual Gemini API key.

### Connection errors

- Check your internet connection
- Verify your API key is valid
- Ensure you haven't exceeded API rate limits

## Features in Detail

### Web Interface
- Clean, modern UI built with Streamlit
- Real-time text input and summarization
- Performance metrics display
- Configuration status indicators
- Responsive design

### CLI Interface
- Simple command-line interaction
- Session ID tracking
- Latency measurement
- Error handling

## License

This project is open source and available for educational purposes.

## Support

For issues or questions:
- Check the [Google Gemini API documentation](https://ai.google.dev/docs)
- Review the [Streamlit documentation](https://docs.streamlit.io)
- Check the [AgentOps documentation](https://docs.agentops.ai)

---

**Built with ❤️ using Google Gemini and Streamlit**