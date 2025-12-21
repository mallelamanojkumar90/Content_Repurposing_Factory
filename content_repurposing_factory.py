"""
Content Repurposing Factory - CrewAI Implementation
A complete agentic workflow system that transforms YouTube videos into multiple content formats.

Author: Senior Python AI Engineer
Framework: CrewAI
"""

import os
from typing import Type
from crewai import Agent, Task, Crew, Process
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from youtube_transcript_api import YouTubeTranscriptApi
import re
from llm_manager import get_llm_with_fallback


# ============================================================================
# CUSTOM TOOLS
# ============================================================================

class YouTubeTranscriptInput(BaseModel):
    """Input schema for YouTube Transcript Tool."""
    youtube_url: str = Field(..., description="The full YouTube video URL")


class YouTubeTranscriptTool(BaseTool):
    """Custom tool to extract transcripts from YouTube videos."""
    
    name: str = "YouTube Transcript Extractor"
    description: str = (
        "Extracts the full transcript from a YouTube video URL. "
        "Provide the complete YouTube URL (e.g., https://www.youtube.com/watch?v=VIDEO_ID)"
    )
    args_schema: Type[BaseModel] = YouTubeTranscriptInput
    
    def _run(self, youtube_url: str) -> str:
        """
        Extract transcript from YouTube URL using robust multi-method approach.
        
        Args:
            youtube_url: Full YouTube video URL
            
        Returns:
            Complete transcript text or detailed error message
        """
        import datetime
        debug_file = "transcript_debug.log"
        
        def log_debug(message):
            with open(debug_file, 'a', encoding='utf-8') as f:
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{timestamp}] {message}\n")
        
        log_debug(f"\n{'='*80}")
        log_debug(f"NEW TRANSCRIPT EXTRACTION ATTEMPT")
        log_debug(f"URL: {youtube_url}")
        
        # Import the robust extractor
        try:
            from transcript_extractor import extract_transcript_robust
            log_debug("✅ Successfully imported transcript_extractor")
        except Exception as import_error:
            log_debug(f"❌ Failed to import transcript_extractor: {import_error}")
            return f"❌ Module import error: {str(import_error)}\nPlease ensure youtube_transcript_api is installed."
        
        try:
            log_debug(f"Calling extract_transcript_robust...")
            
            # Use robust extraction with multiple fallback methods
            result = extract_transcript_robust(youtube_url)
            
            log_debug(f"Result received - Success: {result['success']}")
            log_debug(f"Video ID: {result.get('video_id')}")
            
            if result['success']:
                transcript = result['transcript']
                method = result['method']
                
                log_debug(f"✅ SUCCESS! Method: {method}")
                log_debug(f"✅ Transcript length: {len(transcript)} characters")
                log_debug(f"✅ First 200 chars: {transcript[:200]}")
                
                return (
                    f"✅ Transcript successfully extracted!\n\n"
                    f"Method: {method}\n"
                    f"Length: {len(transcript)} characters\n"
                    f"Video ID: {result['video_id']}\n\n"
                    f"Transcript:\n{transcript}"
                )
            else:
                video_id = result.get('video_id', 'unknown')
                errors = result.get('error', 'Unknown error')
                
                log_debug(f"❌ FAILED for video: {video_id}")
                log_debug(f"❌ Error: {errors}")
                
                return (
                    f"❌ Could not extract transcript from video: {video_id}\n\n"
                    f"Attempted Methods:\n{errors}\n\n"
                    f"Possible Reasons:\n"
                    f"1. Video has no captions/subtitles enabled\n"
                    f"2. Captions are disabled by the video owner\n"
                    f"3. Video is private, age-restricted, or region-locked\n"
                    f"4. Video is a live stream or premiere\n\n"
                    f"💡 Suggestions:\n"
                    f"• Try a different video with confirmed captions\n"
                    f"• Check if the video has the 'CC' button on YouTube\n"
                    f"• Use videos from educational channels (they usually have captions)\n"
                    f"• Try popular videos which often have auto-generated captions"
                )
                
        except Exception as e:
            log_debug(f"❌ EXCEPTION: {str(e)}")
            import traceback
            log_debug(f"Traceback: {traceback.format_exc()}")
            
            return (
                f"❌ Unexpected error during transcript extraction:\n\n"
                f"Error: {str(e)}\n\n"
                f"Please ensure:\n"
                f"1. The URL is a valid YouTube video URL\n"
                f"2. You have internet connectivity\n"
                f"3. The video is publicly accessible"
            )
    
    def _extract_video_id(self, url: str) -> str:
        """Extract video ID from various YouTube URL formats."""
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?#]+)',
            r'youtube\.com\/embed\/([^&\n?#]+)',
            r'youtube\.com\/v\/([^&\n?#]+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None


# ============================================================================
# AGENTS DEFINITION
# ============================================================================

def create_content_researcher(llm=None) -> Agent:
    """
    Agent 1: The Content Researcher
    Analyzes YouTube videos and extracts key insights.
    """
    return Agent(
        role="Senior Video Analyst",
        goal=(
            "Extract the transcript from a YouTube URL and summarize the core technical concepts, "
            "key takeaways, and specific quotes that would be valuable for content repurposing"
        ),
        backstory=(
            "You are an expert video analyst with a keen eye for identifying the most important "
            "information in technical content. You excel at distilling complex videos into "
            "structured summaries that capture the essence of the material. Your summaries "
            "include specific quotes, technical concepts, and actionable takeaways."
        ),
        tools=[YouTubeTranscriptTool()],
        verbose=False,
        allow_delegation=False,
        llm=llm
    )


def create_blog_editor(llm=None) -> Agent:
    """
    Agent 2: The Blog Editor
    Transforms research into engaging blog posts.
    """
    return Agent(
        role="Tech Blog Writer",
        goal=(
            "Transform the video analysis into a full-length, engaging blog post formatted in "
            "Markdown with proper H2 headers, code block placeholders, and SEO optimization"
        ),
        backstory=(
            "You are a seasoned tech blog writer with years of experience creating engaging, "
            "SEO-optimized content. You know how to structure articles for maximum readability, "
            "using proper headings, bullet points, and code examples. Your writing style is "
            "clear, informative, and engaging, making complex technical topics accessible to "
            "a broad audience."
        ),
        verbose=False,
        allow_delegation=False,
        llm=llm
    )


def create_social_media_strategist(llm=None) -> Agent:
    """
    Agent 3: The Social Media Strategist
    Creates viral social media content from blog posts.
    """
    return Agent(
        role="Viral Content Creator",
        goal=(
            "Transform blog posts into compelling social media content, including a Twitter "
            "thread (5 tweets, punchy, with thread emoji) and a LinkedIn post (professional "
            "tone with bullet points)"
        ),
        backstory=(
            "You are a social media expert who understands the nuances of different platforms. "
            "You know how to craft viral Twitter threads with hooks, emojis, and perfect pacing. "
            "You also excel at creating professional LinkedIn posts that drive engagement in "
            "B2B contexts. Your content consistently performs above average in reach and engagement."
        ),
        verbose=False,
        allow_delegation=False,
        llm=llm
    )


# ============================================================================
# TASKS DEFINITION
# ============================================================================

def create_research_task(agent: Agent, youtube_url: str) -> Task:
    """
    Task 1: Extract and analyze the video content.
    """
    return Task(
        description=(
            f"Extract the transcript from this YouTube video: {youtube_url}\n\n"
            "Then analyze the content and provide:\n"
            "1. A comprehensive summary of the main topic\n"
            "2. Core technical concepts explained in the video\n"
            "3. Key takeaways (at least 5)\n"
            "4. Specific memorable quotes from the video\n"
            "5. Target audience identification\n"
            "6. Main pain points or problems addressed\n\n"
            "Be thorough and extract as much valuable information as possible."
        ),
        expected_output=(
            "A detailed analysis document containing: summary, technical concepts, "
            "key takeaways, quotes, target audience, and pain points addressed"
        ),
        agent=agent
    )


def create_blog_writing_task(agent: Agent) -> Task:
    """
    Task 2: Write the blog post based on the analysis.
    """
    return Task(
        description=(
            "Using the video analysis provided, create a comprehensive, SEO-optimized blog post.\n\n"
            "Requirements:\n"
            "- Format: Markdown\n"
            "- Structure: Title (H1), Introduction, multiple H2 sections, Conclusion\n"
            "- Length: 1000-1500 words\n"
            "- Include: Code block placeholders where relevant (use ```language syntax)\n"
            "- SEO: Include meta description suggestion and 5 relevant keywords\n"
            "- Tone: Engaging, informative, and accessible\n"
            "- Include: Bullet points, numbered lists, and proper formatting\n\n"
            "Make it compelling and ready to publish!"
        ),
        expected_output=(
            "A complete blog post in Markdown format with title, meta description, "
            "keywords, introduction, body sections with H2 headers, code blocks, and conclusion"
        ),
        agent=agent
    )


def create_social_media_task(agent: Agent) -> Task:
    """
    Task 3: Generate social media copy based on the blog post.
    """
    return Task(
        description=(
            "Create a comprehensive content package with THREE sections:\n\n"
            "**BLOG POST**\n"
            "[Include the complete blog post from the previous task]\n\n"
            "---\n\n"
            "**1. TWITTER THREAD (5 tweets)**\n"
            "   - Tweet 1: Hook with thread emoji 🧵\n"
            "   - Tweets 2-4: Key insights (punchy, engaging)\n"
            "   - Tweet 5: Call-to-action\n"
            "   - Each tweet max 280 characters\n"
            "   - Use relevant emojis and hashtags\n\n"
            "---\n\n"
            "**2. LINKEDIN POST**\n"
            "   - Professional tone\n"
            "   - Opening hook\n"
            "   - 3-5 bullet points with key insights\n"
            "   - Call-to-action\n"
            "   - Relevant hashtags (3-5)\n"
            "   - Length: 150-200 words\n\n"
            "CRITICAL: Output must include ALL THREE sections with exact headers above!"
        ),
        expected_output=(
            "Complete content package with three sections: (1) **BLOG POST** with full blog, "
            "(2) **1. TWITTER THREAD** with 5 tweets, (3) **2. LINKEDIN POST** with bullet points. "
            "Sections separated by --- with exact header format."
        ),
        agent=agent
    )


# ============================================================================
# CREW ORCHESTRATION
# ============================================================================

class ContentRepurposingFactory:
    """
    Main orchestrator class for the Content Repurposing Factory.
    Manages the entire workflow from YouTube URL to multiple content outputs.
    """
    
    def __init__(self, youtube_url: str, llm_model: str = "gpt-4o-mini"):
        """
        Initialize the Content Repurposing Factory.
        
        Args:
            youtube_url: The YouTube video URL to process
            llm_model: The LLM model to use (default: gpt-4o-mini)
        """
        self.youtube_url = youtube_url
        self.llm = get_llm_with_fallback(model_name=llm_model, temperature=0.7)
        
        # Create agents
        self.researcher = create_content_researcher(llm=self.llm)
        self.blog_editor = create_blog_editor(llm=self.llm)
        self.social_strategist = create_social_media_strategist(llm=self.llm)
        
        # Create tasks
        self.research_task = create_research_task(self.researcher, youtube_url)
        self.blog_task = create_blog_writing_task(self.blog_editor)
        self.social_task = create_social_media_task(self.social_strategist)
        
        # Create crew
        self.crew = Crew(
            agents=[self.researcher, self.blog_editor, self.social_strategist],
            tasks=[self.research_task, self.blog_task, self.social_task],
            process=Process.sequential,
            verbose=False
        )
    
    def run(self) -> dict:
        """
        Execute the content repurposing workflow.
        
        Returns:
            Dictionary containing all generated content
        """
        print("\n" + "="*80)
        print("🏭 CONTENT REPURPOSING FACTORY - STARTING")
        print("="*80)
        print(f"📹 Processing YouTube URL: {self.youtube_url}")
        print("="*80 + "\n")
        
        # Execute the crew
        result = self.crew.kickoff()
        
        print("\n" + "="*80)
        print("✅ CONTENT REPURPOSING FACTORY - COMPLETED")
        print("="*80 + "\n")
        
        return {
            'youtube_url': self.youtube_url,
            'result': result
        }
    
    def save_outputs(self, output_dir: str = "output") -> None:
        """
        Run the workflow and save outputs to files.
        
        Args:
            output_dir: Directory to save output files
        """
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Run the workflow
        result = self.run()
        
        # Save the complete output
        output_file = os.path.join(output_dir, "complete_output.txt")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(str(result['result']))
        
        print(f"\n💾 Output saved to: {output_file}")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """
    Main execution function.
    Demonstrates how to use the Content Repurposing Factory.
    """
    # Example YouTube URL (replace with your own)
    YOUTUBE_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    
    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not found in environment variables.")
        print("Please set your OpenAI API key before running this script.")
        print("\nExample:")
        print('  export OPENAI_API_KEY="your-api-key-here"  # Linux/Mac')
        print('  set OPENAI_API_KEY=your-api-key-here       # Windows')
        return
    
    # Create and run the factory
    factory = ContentRepurposingFactory(youtube_url=YOUTUBE_URL)
    factory.save_outputs()


if __name__ == "__main__":
    main()
