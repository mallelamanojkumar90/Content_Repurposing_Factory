"""
Flask Web Server for Content Repurposing Factory
Provides REST API for the web UI
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import os
import sys
from content_repurposing_factory import ContentRepurposingFactory

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__, static_folder='static')
CORS(app)  # Enable CORS for development

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """Serve the main HTML page."""
    return send_from_directory('static', 'index.html')


@app.route('/style.css')
def style():
    """Serve the CSS file."""
    return send_from_directory('static', 'style.css')


@app.route('/app.js')
def app_js():
    """Serve the JavaScript file."""
    return send_from_directory('static', 'app.js')


@app.route('/api/generate', methods=['POST'])
def generate_content():
    """
    Generate content from YouTube URL.
    
    Request JSON:
        {
            "youtube_url": "https://www.youtube.com/watch?v=...",
            "model": "gpt-4o-mini"
        }
    
    Response JSON:
        {
            "success": true,
            "result": "Generated content...",
            "youtube_url": "..."
        }
    """
    try:
        # Get request data
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No data provided'
            }), 400
        
        youtube_url = data.get('youtube_url')
        model = data.get('model', 'gpt-4o-mini')
        
        # Validate inputs
        if not youtube_url:
            return jsonify({
                'success': False,
                'error': 'YouTube URL is required'
            }), 400
        
        if 'youtube.com' not in youtube_url and 'youtu.be' not in youtube_url:
            return jsonify({
                'success': False,
                'error': 'Invalid YouTube URL'
            }), 400
        
        # Check for API keys
        api_keys = [
            os.getenv('OPENAI_API_KEY'),
            os.getenv('ANTHROPIC_API_KEY'),
            os.getenv('GOOGLE_API_KEY'),
            os.getenv('GROQ_API_KEY')
        ]
        if not any(api_keys):
            return jsonify({
                'success': False,
                'error': 'No LLM API keys configured. Please set at least one of (OPENAI_API_KEY, ANTHROPIC_API_KEY, GOOGLE_API_KEY, GROQ_API_KEY) in your .env file.'
            }), 500
        
        # Create factory and generate content
        print(f"\n{'='*80}")
        print(f"🎬 Processing request:")
        print(f"   URL: {youtube_url}")
        print(f"   Model: {model}")
        print(f"{'='*80}\n")
        
        factory = ContentRepurposingFactory(
            youtube_url=youtube_url,
            llm_model=model
        )
        
        # Run the factory
        result = factory.run()
        
        print(f"\n{'='*80}")
        print(f"✅ Content generated successfully!")
        print(f"{'='*80}\n")
        
        # Return success response
        return jsonify({
            'success': True,
            'result': str(result['result']),
            'youtube_url': youtube_url,
            'model': model
        })
        
    except Exception as e:
        print(f"\n{'='*80}")
        print(f"❌ Error: {str(e)}")
        print(f"{'='*80}\n")
        
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'message': 'Content Repurposing Factory API is running'
    })


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("\n" + "="*80)
    print("🏭 CONTENT REPURPOSING FACTORY - WEB SERVER")
    print("="*80)
    print("\n🌐 Starting web server...")
    print("📍 URL: http://localhost:5000")
    print("\n💡 Press Ctrl+C to stop the server")
    print("="*80 + "\n")
    
    # Run the Flask app
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
