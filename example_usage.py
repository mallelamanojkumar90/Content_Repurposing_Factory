"""
Example Usage Script for Content Repurposing Factory

This script demonstrates different ways to use the Content Repurposing Factory.
"""

import os
from dotenv import load_dotenv
from content_repurposing_factory import ContentRepurposingFactory

# Load environment variables
load_dotenv()


def example_basic_usage():
    """Example 1: Basic usage with default settings."""
    print("\n" + "="*80)
    print("EXAMPLE 1: Basic Usage")
    print("="*80 + "\n")
    
    # Replace with your YouTube URL
    youtube_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    # Create factory and run
    factory = ContentRepurposingFactory(youtube_url=youtube_url)
    factory.save_outputs(output_dir="output/example1")


def example_custom_model():
    """Example 2: Using a different LLM model."""
    print("\n" + "="*80)
    print("EXAMPLE 2: Custom Model (GPT-4)")
    print("="*80 + "\n")
    
    youtube_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    # Use GPT-4 for higher quality output
    factory = ContentRepurposingFactory(
        youtube_url=youtube_url,
        llm_model="gpt-4"
    )
    factory.save_outputs(output_dir="output/example2")


def example_get_result_object():
    """Example 3: Get result object instead of saving to file."""
    print("\n" + "="*80)
    print("EXAMPLE 3: Get Result Object")
    print("="*80 + "\n")
    
    youtube_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    factory = ContentRepurposingFactory(youtube_url=youtube_url)
    result = factory.run()
    
    # Access the result
    print("\n📊 Result Summary:")
    print(f"YouTube URL: {result['youtube_url']}")
    print(f"Result Type: {type(result['result'])}")
    print("\n✅ You can now process the result programmatically")


def main():
    """Main function to run examples."""
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found!")
        print("\nPlease set your OpenAI API key:")
        print("1. Copy .env.example to .env")
        print("2. Add your API key to .env")
        print("\nOr set it as an environment variable:")
        print('  export OPENAI_API_KEY="your-key"  # Linux/Mac')
        print('  set OPENAI_API_KEY=your-key       # Windows')
        return
    
    print("\n🏭 Content Repurposing Factory - Examples")
    print("="*80)
    
    # Choose which example to run
    print("\nAvailable Examples:")
    print("1. Basic Usage (default model)")
    print("2. Custom Model (GPT-4)")
    print("3. Get Result Object")
    print("4. Run All Examples")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        example_basic_usage()
    elif choice == "2":
        example_custom_model()
    elif choice == "3":
        example_get_result_object()
    elif choice == "4":
        example_basic_usage()
        example_custom_model()
        example_get_result_object()
    else:
        print("Invalid choice. Running basic example...")
        example_basic_usage()
    
    print("\n" + "="*80)
    print("✅ Examples completed!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
