# 🏭 Content Repurposing Factory

An intelligent **Agentic Workflow System** built with **CrewAI** that automatically transforms YouTube videos into multiple content formats: SEO-optimized blog posts, Twitter threads, and LinkedIn posts.

## 🌟 Features

✅ **Robust Transcript Extraction** - Works with auto-generated captions, manual captions, and multiple languages  
✅ **Complete Content Package** - Blog post + Twitter thread + LinkedIn post in one go  
✅ **Beautiful Web UI** - Modern glassmorphism design with real-time progress tracking  
✅ **CLI Support** - Command-line interface for automation  
✅ **Multiple LLM Models** - Support for GPT-4, GPT-4o-mini, and more

## 🌐 Web Interface (Recommended)

**NEW:** Beautiful web-based UI for easy content generation! No command line needed.

### Quick Start - Web UI

```bash
# 1. Install dependencies
uv pip install -r requirements.txt

# 2. Set up your API key in .env file
OPENAI_API_KEY=your-key-here

# 3. Start the web server
python web_server.py

# 4. Open your browser
http://localhost:5000
```

👉 [See Full Web UI Guide](WEB_UI_GUIDE.md) for detailed instructions.

### Web UI Features

- 🎨 **Modern Design** - Glassmorphism UI with vibrant gradients
- 📊 **Progress Tracking** - Real-time updates during generation
- 📑 **Tabbed Results** - Separate tabs for Blog, Twitter, and LinkedIn
- 📋 **Copy to Clipboard** - One-click copying for each content type
- 🔄 **Easy Regeneration** - Generate new content with different URLs
- 📱 **Responsive** - Works on desktop and mobile

## 🎯 What It Does

This system uses AI agents working collaboratively to:

1. **Extract YouTube Transcripts** - Robust extraction with multiple fallback methods

   - Auto-generated captions ✅
   - Manual captions ✅
   - Multiple languages with translation ✅
   - Regional language variations ✅

2. **Generate Blog Posts** - Comprehensive SEO-optimized articles

   - 1000-1500 words
   - Markdown formatting
   - H1/H2 structure
   - Meta descriptions and keywords
   - Code block placeholders

3. **Create Twitter Threads** - Engaging 5-tweet threads

   - Hook with thread emoji 🧵
   - Punchy insights (280 chars each)
   - Relevant emojis and hashtags
   - Call-to-action

4. **Produce LinkedIn Posts** - Professional B2B content
   - Opening hook
   - 3-5 bullet points
   - 150-200 words
   - Professional tone
   - Relevant hashtags

## 🏗️ Architecture

### AI Agents

1. **Content Researcher** (Senior Video Analyst)

   - Extracts transcripts using custom tool
   - Analyzes technical concepts
   - Identifies key takeaways
   - Determines target audience

2. **Blog Editor** (Tech Blog Writer)

   - Transforms analysis into blog posts
   - Optimizes for SEO
   - Formats in Markdown
   - Includes code examples

3. **Social Media Strategist** (Viral Content Creator)
   - Creates platform-specific content
   - Adapts tone for each platform
   - Includes engagement elements
   - Optimizes for virality

### Workflow

```
YouTube URL → Transcript Extraction → Content Analysis → Blog Writing → Social Media Creation
```

## 🚀 Installation

### Prerequisites

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer
- OpenAI API key

### Setup

```bash
# 1. Clone or navigate to the project
cd Content_Repurposing_Factory

# 2. Install uv (if not already installed)
# Windows (PowerShell):
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
# macOS/Linux:
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. Create virtual environment
uv venv

# 4. Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 5. Install dependencies
uv pip install -r requirements.txt

# 6. Set up environment variables
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

## 💻 Usage

### Option 1: Web UI (Recommended)

```bash
python web_server.py
# Open http://localhost:5000 in your browser
```

### Option 2: Command Line

```bash
# Basic usage
python repurpose.py "https://www.youtube.com/watch?v=VIDEO_ID"

# Use different model
python repurpose.py "https://www.youtube.com/watch?v=VIDEO_ID" --model gpt-4

# Custom output directory
python repurpose.py "https://www.youtube.com/watch?v=VIDEO_ID" --output my_content

# See all options
python repurpose.py --help
```

### Option 3: Python Code

```python
from content_repurposing_factory import ContentRepurposingFactory

# Initialize
factory = ContentRepurposingFactory(
    youtube_url="https://www.youtube.com/watch?v=VIDEO_ID",
    llm_model="gpt-4o-mini"  # or "gpt-4"
)

# Generate and save
factory.save_outputs(output_dir="output")
```

## 📁 Project Structure

```
Content_Repurposing_Factory/
├── static/                         # Web UI files
│   ├── index.html                  # Main interface
│   ├── style.css                   # Styling
│   └── app.js                      # Frontend logic
├── web_server.py                   # Flask backend
├── content_repurposing_factory.py  # Core CrewAI logic
├── transcript_extractor.py         # Robust transcript extraction
├── repurpose.py                    # CLI script
├── requirements.txt                # Dependencies
├── .env.example                    # Environment template
├── WEB_UI_GUIDE.md                 # Web UI documentation
├── TRANSCRIPT_TROUBLESHOOTING.md   # Transcript help
└── output/                         # Generated content
```

## 🔧 Technical Details

### Enhanced Transcript Extraction

The system uses a robust multi-method approach:

1. **Method 1**: Direct English transcript (manual or auto-generated)
2. **Method 2**: List all transcripts, find English
3. **Method 3**: Any language with automatic translation to English
4. **Method 4**: Common language codes (en-US, es, fr, de, etc.)

**Success Rate**: ~80-90% of videos with captions

### Dependencies

- **crewai** - Agentic workflow framework
- **langchain** - LLM orchestration
- **youtube-transcript-api** - Transcript extraction
- **flask** - Web server
- **flask-cors** - CORS support
- **openai** - LLM provider
- **python-dotenv** - Environment management

## 📝 Output Format

### Blog Post

- Markdown formatted
- 1000-1500 words
- SEO optimized
- H1/H2 structure
- Meta description
- Keywords

### Twitter Thread

- 5 tweets
- 280 characters each
- Emojis and hashtags
- Thread emoji 🧵
- Call-to-action

### LinkedIn Post

- Professional tone
- 150-200 words
- Bullet points
- 3-5 hashtags
- Engagement hook

## ⚠️ Important Notes

- **API Costs**: Multiple LLM calls are made. Monitor your usage.
- **Video Requirements**: Videos must have captions/subtitles.
- **Best Results**: Use videos from educational channels, TED Talks, tech tutorials.
- **Rate Limits**: Respect YouTube and OpenAI rate limits.

## 🐛 Troubleshooting

### Transcript Extraction Issues

See [TRANSCRIPT_TROUBLESHOOTING.md](TRANSCRIPT_TROUBLESHOOTING.md) for detailed help.

**Quick Tips:**

- Verify video has CC button on YouTube
- Try TED Talks or Khan Academy videos (always have captions)
- Check if video is public and not age-restricted

### API Key Issues

```bash
# Verify .env file exists
cat .env

# Should contain:
OPENAI_API_KEY=sk-...
```

### Web Server Issues

```bash
# Check if port 5000 is available
# Windows:
netstat -ano | findstr :5000

# Stop conflicting process or use different port in web_server.py
```

## 🎨 Customization

### Change AI Behavior

Edit agent definitions in `content_repurposing_factory.py`:

```python
def create_content_researcher() -> Agent:
    return Agent(
        role="Your Custom Role",
        goal="Your custom goal",
        backstory="Your custom backstory",
        # Customize further
    )
```

### Modify Output Format

Edit task descriptions to change requirements:

```python
def create_blog_writing_task(agent: Agent) -> Task:
    return Task(
        description="Your custom requirements...",
        expected_output="Your expected format..."
    )
```

### Use Different LLM

```python
# In ContentRepurposingFactory.__init__
from langchain_anthropic import ChatAnthropic

self.llm = ChatAnthropic(model="claude-3-opus")
```

## 📚 Resources

- [CrewAI Documentation](https://docs.crewai.com/)
- [LangChain Documentation](https://python.langchain.com/)
- [YouTube Transcript API](https://github.com/jdepoix/youtube-transcript-api)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 🤝 Contributing

Feel free to:

- Add more agents (Instagram, TikTok, etc.)
- Implement additional tools
- Enhance error handling
- Add more output formats
- Improve the UI

## 📄 License

This project is provided as-is for educational and demonstration purposes.

---

**Built with ❤️ using CrewAI Framework**

🌟 **Star this repo if you find it useful!**
