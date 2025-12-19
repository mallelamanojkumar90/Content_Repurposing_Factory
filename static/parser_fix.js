// ============================================================================
// Parse Content Sections - FIXED VERSION
// ============================================================================

function parseContentSections(text) {
  const sections = {
    blog: "",
    twitter: "",
    linkedin: "",
  };

  // The output format from CrewAI is:
  // **1. Twitter Thread (5 tweets)**
  // [twitter content]
  // ---
  // **2. LinkedIn Post**
  // [linkedin content]
  
  // Look for numbered sections with ** markers
  const twitterPattern = /\*\*1\.\s*Twitter Thread[^*]*\*\*\s*([\s\S]*?)(?=\n---|\*\*2\.|$)/i;
  const linkedinPattern = /\*\*2\.\s*LinkedIn Post[^*]*\*\*\s*([\s\S]*?)(?=\n---|\*\*3\.|$)/i;
  
  const twitterMatch = text.match(twitterPattern);
  const linkedinMatch = text.match(linkedinPattern);
  
  if (twitterMatch) {
    sections.twitter = twitterMatch[1].trim();
    console.log("✅ Twitter section extracted");
  }
  
  if (linkedinMatch) {
    sections.linkedin = linkedinMatch[1].trim();
    console.log("✅ LinkedIn section extracted");
  }
  
  // Look for blog content before the numbered sections
  const beforeTwitterPattern = /\*\*1\.\s*Twitter Thread/i;
  const parts = text.split(beforeTwitterPattern);
  const beforeTwitter = parts[0];
  
  if (beforeTwitter && beforeTwitter.trim().length > 50) {
    sections.blog = beforeTwitter.trim();
    console.log("✅ Blog section extracted");
  } else {
    // No blog content found
    sections.blog = "⚠️ Blog post was not generated.\n\nThe AI only produced social media content. This might happen if:\n- The video transcript was too short\n- The AI focused on social media optimization\n- There was an issue with the blog writing task\n\nPlease try again or use a longer video.";
    console.log("⚠️ No blog content found");
  }

  return sections;
}

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { parseContentSections };
}
