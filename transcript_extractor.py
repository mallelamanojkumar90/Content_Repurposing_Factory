"""
WORKING Transcript Extraction using youtube-transcript-api v0.6.3+
Uses correct API: .list() and .fetch(), and accesses .snippets properly
"""

from youtube_transcript_api import YouTubeTranscriptApi
import re


def extract_video_id(url: str) -> str:
    """Extract video ID from YouTube URL."""
    patterns = [
        r'(?:v=|/)([0-9A-Za-z_-]{11}).*',
        r'(?:embed/)([0-9A-Za-z_-]{11})',
        r'(?:watch\?v=)([0-9A-Za-z_-]{11})'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def extract_transcript_robust(youtube_url: str) -> dict:
    """
    Extract transcript from YouTube video using CORRECT API.
    
    Returns:
        dict with keys: success, transcript, method, error, video_id
    """
    video_id = extract_video_id(youtube_url)
    
    if not video_id:
        return {
            'success': False,
            'transcript': None,
            'method': None,
            'error': 'Could not extract video ID from URL',
            'video_id': None
        }
    
    try:
        # CORRECT API: Use .list() to get available transcripts, then .fetch()
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        
        # Try to get English transcript first
        for transcript in transcript_list:
            if transcript.language_code.startswith('en'):
                # Fetch the transcript data
                fetched_data = transcript.fetch()
                
                # Extract text from snippets
                transcript_text = " ".join([snippet.text for snippet in fetched_data.snippets])
                
                return {
                    'success': True,
                    'transcript': transcript_text,
                    'method': f'English transcript ({transcript.language})',
                    'error': None,
                    'video_id': video_id
                }
        
        # If no English, get the first available transcript
        if transcript_list:
            first_transcript = list(transcript_list)[0]
            fetched_data = first_transcript.fetch()
            transcript_text = " ".join([snippet.text for snippet in fetched_data.snippets])
            
            return {
                'success': True,
                'transcript': transcript_text,
                'method': f'Transcript in {first_transcript.language}',
                'error': None,
                'video_id': video_id
            }
        
        return {
            'success': False,
            'transcript': None,
            'method': None,
            'error': 'No transcripts available for this video',
            'video_id': video_id
        }
        
    except Exception as e:
        return {
            'success': False,
            'transcript': None,
            'method': None,
            'error': f'Failed to extract transcript: {str(e)}',
            'video_id': video_id
        }


if __name__ == "__main__":
    # Test
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    result = extract_transcript_robust(url)
    print(f"Success: {result['success']}")
    if result['success']:
        print(f"Method: {result['method']}")
        print(f"Length: {len(result['transcript'])}")
        print(f"Preview: {result['transcript'][:200]}")
    else:
        print(f"Error: {result['error']}")
