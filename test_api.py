"""
Test script to figure out the correct youtube-transcript-api usage
"""

print("Testing youtube-transcript-api...")

try:
    import youtube_transcript_api
    print(f"✅ Module imported: {youtube_transcript_api}")
    print(f"Module file: {youtube_transcript_api.__file__}")
    print(f"\nModule contents:")
    print(dir(youtube_transcript_api))
    
    # Try to find the right class/function
    if hasattr(youtube_transcript_api, 'YouTubeTranscriptApi'):
        print("\n✅ Found YouTubeTranscriptApi class")
        api_class = youtube_transcript_api.YouTubeTranscriptApi
        print(f"Class methods: {[m for m in dir(api_class) if not m.startswith('_')]}")
    
    # Try different import styles
    print("\n\nTrying different imports:")
    
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        print("✅ from youtube_transcript_api import YouTubeTranscriptApi - SUCCESS")
        print(f"   Methods: {[m for m in dir(YouTubeTranscriptApi) if not m.startswith('_')]}")
    except Exception as e:
        print(f"❌ from youtube_transcript_api import YouTubeTranscriptApi - FAILED: {e}")
    
    # Try to actually get a transcript
    print("\n\nTrying to get a transcript:")
    video_id = "dQw4w9WgXcQ"
    
    # Method 1: Direct function call
    try:
        from youtube_transcript_api import get_transcript
        result = get_transcript(video_id)
        print(f"✅ get_transcript() function works! Got {len(result)} segments")
    except Exception as e:
        print(f"❌ get_transcript() function failed: {e}")
    
    # Method 2: Class method
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        result = YouTubeTranscriptApi.get_transcript(video_id)
        print(f"✅ YouTubeTranscriptApi.get_transcript() works! Got {len(result)} segments")
    except Exception as e:
        print(f"❌ YouTubeTranscriptApi.get_transcript() failed: {e}")
    
    # Method 3: Instance method
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        api = YouTubeTranscriptApi()
        result = api.get_transcript(video_id)
        print(f"✅ api.get_transcript() works! Got {len(result)} segments")
    except Exception as e:
        print(f"❌ api.get_transcript() failed: {e}")
        
except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
