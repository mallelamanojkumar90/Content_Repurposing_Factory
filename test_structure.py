"""Test to understand transcript structure"""
from youtube_transcript_api import YouTubeTranscriptApi

video_id = "dQw4w9WgXcQ"
api = YouTubeTranscriptApi()
transcript_list = api.list(video_id)

print("Available transcripts:")
for t in transcript_list:
    print(f"  - {t.language} ({t.language_code})")
    
# Get first transcript
first = list(transcript_list)[0]
print(f"\nFetching: {first.language}")

data = first.fetch()
print(f"Type of data: {type(data)}")
print(f"Data attributes: {dir(data)}")

# Try to access the actual transcript
if hasattr(data, 'snippets'):
    print(f"\nSnippets: {len(data.snippets)}")
    if data.snippets:
        print(f"First snippet type: {type(data.snippets[0])}")
        print(f"First snippet: {data.snippets[0]}")
        
if hasattr(data, 'text'):
    print(f"\nText attribute: {data.text[:200]}")
