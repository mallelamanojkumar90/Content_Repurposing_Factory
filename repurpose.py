"""
Dynamic Content Repurposing Factory
Run this script with a YouTube URL as an argument to generate content dynamically.

Usage:
    python repurpose.py "https://www.youtube.com/watch?v=VIDEO_ID"
    python repurpose.py "https://www.youtube.com/watch?v=VIDEO_ID" --model gpt-4
    python repurpose.py "https://www.youtube.com/watch?v=VIDEO_ID" --output my_content
"""

import sys
import argparse
from dotenv import load_dotenv
from content_repurposing_factory import ContentRepurposingFactory

# Load environment variables
load_dotenv()


def main():
    """Main function with command-line argument parsing."""
    
    # Create argument parser
    parser = argparse.ArgumentParser(
        description='🏭 Content Repurposing Factory - Transform YouTube videos into blog posts and social media content',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python repurpose.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  python repurpose.py "https://youtu.be/dQw4w9WgXcQ" --model gpt-4
  python repurpose.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --output my_content
        """
    )
    
    # Required argument: YouTube URL
    parser.add_argument(
        'youtube_url',
        type=str,
        help='YouTube video URL to process (e.g., https://www.youtube.com/watch?v=VIDEO_ID)'
    )
    
    # Optional arguments
    parser.add_argument(
        '--model',
        type=str,
        default='gpt-4o-mini',
        choices=['gpt-4o-mini', 'gpt-4', 'gpt-4o', 'gpt-3.5-turbo'],
        help='LLM model to use (default: gpt-4o-mini)'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default='output',
        help='Output directory for generated content (default: output)'
    )
    
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Display configuration
    print("\n" + "="*80)
    print("🏭 CONTENT REPURPOSING FACTORY - CONFIGURATION")
    print("="*80)
    print(f"📹 YouTube URL: {args.youtube_url}")
    print(f"🤖 LLM Model: {args.model}")
    print(f"📁 Output Directory: {args.output}")
    print("="*80 + "\n")
    
    # Validate URL
    if not ('youtube.com' in args.youtube_url or 'youtu.be' in args.youtube_url):
        print("❌ Error: Invalid YouTube URL")
        print("Please provide a valid YouTube URL (e.g., https://www.youtube.com/watch?v=VIDEO_ID)")
        sys.exit(1)
    
    try:
        # Create factory instance
        factory = ContentRepurposingFactory(
            youtube_url=args.youtube_url,
            llm_model=args.model
        )
        
        # Run and save outputs
        factory.save_outputs(output_dir=args.output)
        
        print("\n" + "="*80)
        print("✅ SUCCESS! Content generated successfully!")
        print("="*80)
        print(f"\n📂 Check your content in: {args.output}/complete_output.txt")
        print("\n💡 The output contains:")
        print("   • SEO-optimized blog post (Markdown)")
        print("   • Twitter thread (5 tweets)")
        print("   • LinkedIn post (professional)")
        print("\n" + "="*80 + "\n")
        
    except Exception as e:
        print("\n" + "="*80)
        print("❌ ERROR!")
        print("="*80)
        print(f"Error: {str(e)}")
        print("\n💡 Common issues:")
        print("   • Video doesn't have captions/subtitles")
        print("   • Invalid YouTube URL")
        print("   • OPENAI_API_KEY not set in .env file")
        print("   • Network connectivity issues")
        print("="*80 + "\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
