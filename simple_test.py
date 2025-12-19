"""Test youtube-transcript-api"""
import sys

try:
    from youtube_transcript_api import YouTubeTranscriptApi
    print("Import successful")
    print("Class methods:", [m for m in dir(YouTubeTranscriptApi) if not m.startswith('_')])
    
    # Test getting transcript
    video_id = "dQw4w9WgXcQ"
    
    # Try as static method
    try:
        result = YouTubeTranscriptApi.get_transcript(video_id)
        print(f"SUCCESS: Static method works! Got {len(result)} segments")
        print(f"First segment: {result[0]}")
        sys.exit(0)
    except AttributeError as e:
        print(f"Static method failed: {e}")
    except Exception as e:
        print(f"Static method error: {e}")
    
    # Try as instance method
    try:
        api = YouTubeTranscriptApi()
        result = api.get_transcript(video_id)
        print(f"SUCCESS: Instance method works! Got {len(result)} segments")
        sys.exit(0)
    except AttributeError as e:
        print(f"Instance method failed: {e}")
    except Exception as e:
        print(f"Instance method error: {e}")
        
    print("FAILED: No method worked")
    sys.exit(1)
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
