"""
Quick Run Script - Content Repurposing Factory
Simply edit the YOUTUBE_URL below and run this script!
"""

from dotenv import load_dotenv
from content_repurposing_factory import ContentRepurposingFactory

# Load environment variables from .env file
load_dotenv()

# ============================================================================
# 🎯 EDIT THIS URL - Replace with your YouTube video URL
# ============================================================================
YOUTUBE_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# ============================================================================
# Optional: Change the LLM model (default is gpt-4o-mini)
# Options: "gpt-4o-mini", "gpt-4", "gpt-4o", "gpt-3.5-turbo"
# ============================================================================
LLM_MODEL = "gpt-4o-mini"

# ============================================================================
# Optional: Change output directory (default is "output")
# ============================================================================
OUTPUT_DIR = "output"


def main():
    """Run the Content Repurposing Factory with your settings."""
    
    print("\n🎬 YouTube URL:", YOUTUBE_URL)
    print("🤖 LLM Model:", LLM_MODEL)
    print("📁 Output Directory:", OUTPUT_DIR)
    print("\n" + "="*80 + "\n")
    
    # Create and run the factory
    factory = ContentRepurposingFactory(
        youtube_url=YOUTUBE_URL,
        llm_model=LLM_MODEL
    )
    
    # Run and save outputs
    factory.save_outputs(output_dir=OUTPUT_DIR)
    
    print("\n✅ Done! Check the output directory for your content.")


if __name__ == "__main__":
    main()
