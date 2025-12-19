"""
Simple test script to verify transcript extraction works
"""

import sys
sys.path.insert(0, 'c:\\Manojkumar\\development\\Content_Repurposing_Factory')

try:
    from transcript_extractor import extract_transcript_robust
    
    test_url = "https://www.youtube.com/watch?v=8S0FDjFBj8o"
    print(f"\nTesting transcript extraction for: {test_url}\n")
    
    result = extract_transcript_robust(test_url)
    
    print("="*80)
    print(f"Success: {result['success']}")
    print(f"Video ID: {result.get('video_id')}")
    
    if result['success']:
        print(f"Method: {result['method']}")
        print(f"Transcript length: {len(result['transcript'])} characters")
        print(f"\nFirst 500 characters:")
        print(result['transcript'][:500])
    else:
        print(f"\nError: {result['error']}")
    print("="*80)
    
except Exception as e:
    print(f"\nERROR: {e}")
    import traceback
    traceback.print_exc()
