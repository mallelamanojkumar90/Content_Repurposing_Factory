// ============================================================================
// API Configuration
// ============================================================================

const API_BASE_URL = "http://localhost:5000";

// ============================================================================
// DOM Elements
// ============================================================================

const contentForm = document.getElementById("contentForm");
const generateBtn = document.getElementById("generateBtn");
const inputSection = document.getElementById("inputSection");
const progressSection = document.getElementById("progressSection");
const resultsSection = document.getElementById("resultsSection");
const errorSection = document.getElementById("errorSection");

const progressBar = document.getElementById("progressBar");
const progressMessage = document.getElementById("progressMessage");
const step1 = document.getElementById("step1");
const step2 = document.getElementById("step2");
const step3 = document.getElementById("step3");

const blogContent = document.getElementById("blogContent");
const twitterContent = document.getElementById("twitterContent");
const linkedinContent = document.getElementById("linkedinContent");

const errorMessage = document.getElementById("errorMessage");
const newContentBtn = document.getElementById("newContentBtn");
const retryBtn = document.getElementById("retryBtn");

// ============================================================================
// Event Listeners
// ============================================================================

contentForm.addEventListener("submit", handleFormSubmit);
newContentBtn.addEventListener("click", resetForm);
retryBtn.addEventListener("click", resetForm);

// Tab switching
document.querySelectorAll(".tab-btn").forEach((btn) => {
  btn.addEventListener("click", () => switchTab(btn.dataset.tab));
});

// Copy to clipboard
document.querySelectorAll(".btn-copy").forEach((btn) => {
  btn.addEventListener("click", () => copyToClipboard(btn.dataset.target));
});

// ============================================================================
// Form Submission Handler
// ============================================================================

async function handleFormSubmit(e) {
  e.preventDefault();

  const youtubeUrl = document.getElementById("youtubeUrl").value.trim();
  const model = document.getElementById("model").value;

  // Validate URL
  if (!isValidYouTubeUrl(youtubeUrl)) {
    showError("Please enter a valid YouTube URL");
    return;
  }

  // Show progress section
  showSection("progress");

  try {
    // Call API to generate content
    await generateContent(youtubeUrl, model);
  } catch (error) {
    showError(
      error.message || "An unexpected error occurred. Please try again."
    );
  }
}

// ============================================================================
// API Call to Generate Content
// ============================================================================

async function generateContent(youtubeUrl, model) {
  try {
    // Update progress
    updateProgress(0, "Initializing...", 0);

    const response = await fetch(`${API_BASE_URL}/api/generate`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        youtube_url: youtubeUrl,
        model: model,
      }),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error || "Failed to generate content");
    }

    // Simulate progress updates (since we don't have real-time WebSocket yet)
    updateProgress(33, "Extracting transcript from video...", 1);

    const data = await response.json();

    updateProgress(66, "Analyzing content and writing blog post...", 2);

    // Small delay for UX
    await new Promise((resolve) => setTimeout(resolve, 1000));

    updateProgress(100, "Creating social media content...", 3);

    // Small delay before showing results
    await new Promise((resolve) => setTimeout(resolve, 500));

    // Display results
    displayResults(data);
  } catch (error) {
    console.error("Error generating content:", error);
    throw error;
  }
}

// ============================================================================
// Progress Updates
// ============================================================================

function updateProgress(percentage, message, activeStep) {
  // Update progress bar
  progressBar.style.width = `${percentage}%`;

  // Update message
  progressMessage.textContent = message;

  // Update active step
  [step1, step2, step3].forEach((step, index) => {
    if (index < activeStep) {
      step.classList.add("active");
    } else {
      step.classList.remove("active");
    }
  });
}

// ============================================================================
// Display Results
// ============================================================================

function displayResults(data) {
  // Parse the result text to extract different sections
  const resultText = data.result || data.output || "";
  
  // Debug: Log the raw result
  console.log("=== RAW RESULT ===");
  console.log(resultText);
  console.log("=== END RAW RESULT ===");

  // Try to parse the content into sections
  const sections = parseContentSections(resultText);
  
  // Debug: Log parsed sections
  console.log("=== PARSED SECTIONS ===");
  console.log("Blog length:", sections.blog.length);
  console.log("Twitter length:", sections.twitter.length);
  console.log("LinkedIn length:", sections.linkedin.length);
  console.log("=== END PARSED SECTIONS ===");

  // Display each section
  blogContent.textContent = sections.blog || resultText;
  twitterContent.textContent =
    sections.twitter || "Twitter content will appear here";
  linkedinContent.textContent =
    sections.linkedin || "LinkedIn content will appear here";

  // Show results section
  showSection("results");
}

// ============================================================================
// Parse Content Sections
// ============================================================================

function parseContentSections(text) {
  const sections = {
    blog: "",
    twitter: "",
    linkedin: "",
  };

  console.log("Parsing content, length:", text.length);
  console.log("First 200 chars:", text.substring(0, 200));
  
  // The format keeps changing! Try multiple patterns:
  // **Twitter Thread (5 tweets):**
  // **1. TWITTER THREAD:**
  // **1. Twitter Thread**
  
  const textUpper = text.toUpperCase();
  
  // Try to find all three sections
  let blogIndex = textUpper.indexOf("**BLOG POST");
  if (blogIndex === -1) blogIndex = text.indexOf("**Blog Post");
  
  // Try to find Twitter section with various patterns
  let twitterIndex = textUpper.indexOf("**TWITTER THREAD");
  if (twitterIndex === -1) twitterIndex = textUpper.indexOf("**1. TWITTER THREAD");
  if (twitterIndex === -1) twitterIndex = text.indexOf("**Twitter Thread");
  if (twitterIndex === -1) twitterIndex = text.indexOf("**1. Twitter Thread");
  
  // Try to find LinkedIn section with various patterns
  let linkedinIndex = textUpper.indexOf("**LINKEDIN POST");
  if (linkedinIndex === -1) linkedinIndex = textUpper.indexOf("**2. LINKEDIN POST");
  if (linkedinIndex === -1) linkedinIndex = text.indexOf("**LinkedIn Post");
  if (linkedinIndex === -1) linkedinIndex = text.indexOf("**2. LinkedIn Post");
  
  const separator = text.indexOf("\n---\n");
  
  console.log("Blog index:", blogIndex);
  console.log("Twitter index:", twitterIndex);
  console.log("LinkedIn index:", linkedinIndex);
  console.log("Separator index:", separator);
  
  if (blogIndex !== -1 && twitterIndex !== -1 && linkedinIndex !== -1) {
    // All three sections found!
    // Extract blog (from blog marker to Twitter marker)
    const blogStart = text.indexOf("\n", blogIndex) + 1;
    const blogEnd = text.lastIndexOf("\n---\n", twitterIndex);
    sections.blog = text.substring(blogStart, blogEnd > blogStart ? blogEnd : twitterIndex).trim();
    
    // Extract Twitter (from Twitter marker to LinkedIn marker)
    const twitterStart = text.indexOf("\n", twitterIndex) + 1;
    const twitterEnd = text.lastIndexOf("\n---\n", linkedinIndex);
    sections.twitter = text.substring(twitterStart, twitterEnd > twitterStart ? twitterEnd : linkedinIndex).trim();
    
    // Extract LinkedIn (from LinkedIn marker to end)
    const linkedinStart = text.indexOf("\n", linkedinIndex) + 1;
    sections.linkedin = text.substring(linkedinStart).trim();
    
    console.log("✅ All THREE sections extracted!");
  } else if (twitterIndex !== -1 && linkedinIndex !== -1) {
    // Extract blog (everything before Twitter)
    sections.blog = text.substring(0, twitterIndex).trim();
    
    // Extract Twitter (from Twitter marker to separator or LinkedIn marker)
    const twitterEnd = separator !== -1 && separator > twitterIndex && separator < linkedinIndex 
      ? separator 
      : linkedinIndex;
    
    // Skip the header line "**1. Twitter Thread (X tweets)**"
    const twitterStart = text.indexOf("\n", twitterIndex) + 1;
    sections.twitter = text.substring(twitterStart, twitterEnd).trim();
    
    // Extract LinkedIn (from LinkedIn marker to end)
    // Skip the header line "**2. LinkedIn Post**"
    const linkedinStart = text.indexOf("\n", linkedinIndex) + 1;
    sections.linkedin = text.substring(linkedinStart).trim();
    
    console.log("✅ All sections extracted");
  } else if (twitterIndex !== -1) {
    // Only Twitter found
    sections.blog = text.substring(0, twitterIndex).trim();
    const twitterStart = text.indexOf("\n", twitterIndex) + 1;
    sections.twitter = text.substring(twitterStart).trim();
    console.log("✅ Blog and Twitter extracted");
  } else {
    // No clear structure, put everything in blog
    sections.blog = text;
    console.log("⚠️ No structure found, using raw text");
  }
  
  // If blog is too short, show a message
  if (sections.blog.length < 50) {
    sections.blog = "⚠️ No blog post was generated.\n\nOnly social media content was created.";
  }
  
  console.log("Final lengths - Blog:", sections.blog.length, "Twitter:", sections.twitter.length, "LinkedIn:", sections.linkedin.length);

  return sections;
}

// ============================================================================
// Tab Switching
// ============================================================================

function switchTab(tabName) {
  // Update tab buttons
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    if (btn.dataset.tab === tabName) {
      btn.classList.add("active");
    } else {
      btn.classList.remove("active");
    }
  });

  // Update tab panes
  document.querySelectorAll(".tab-pane").forEach((pane) => {
    if (pane.id === tabName) {
      pane.classList.add("active");
    } else {
      pane.classList.remove("active");
    }
  });
}

// ============================================================================
// Copy to Clipboard
// ============================================================================

async function copyToClipboard(targetId) {
  const element = document.getElementById(targetId);
  const text = element.textContent;

  try {
    await navigator.clipboard.writeText(text);

    // Show feedback
    const btn = document.querySelector(`[data-target="${targetId}"]`);
    const originalText = btn.innerHTML;
    btn.innerHTML = "<span>✅</span> Copied!";

    setTimeout(() => {
      btn.innerHTML = originalText;
    }, 2000);
  } catch (error) {
    console.error("Failed to copy:", error);
    alert("Failed to copy to clipboard");
  }
}

// ============================================================================
// Section Management
// ============================================================================

function showSection(sectionName) {
  // Hide all sections
  inputSection.classList.add("hidden");
  progressSection.classList.add("hidden");
  resultsSection.classList.add("hidden");
  errorSection.classList.add("hidden");

  // Show requested section
  switch (sectionName) {
    case "input":
      inputSection.classList.remove("hidden");
      break;
    case "progress":
      progressSection.classList.remove("hidden");
      break;
    case "results":
      resultsSection.classList.remove("hidden");
      break;
    case "error":
      errorSection.classList.remove("hidden");
      break;
  }
}

// ============================================================================
// Error Handling
// ============================================================================

function showError(message) {
  errorMessage.textContent = message;
  showSection("error");
}

// ============================================================================
// Reset Form
// ============================================================================

function resetForm() {
  contentForm.reset();
  showSection("input");
  progressBar.style.width = "0%";
}

// ============================================================================
// Validation
// ============================================================================

function isValidYouTubeUrl(url) {
  const patterns = [
    /^(https?:\/\/)?(www\.)?(youtube\.com\/watch\?v=|youtu\.be\/)[\w-]+/,
    /^(https?:\/\/)?(www\.)?youtube\.com\/embed\/[\w-]+/,
  ];

  return patterns.some((pattern) => pattern.test(url));
}

// ============================================================================
// Initialize
// ============================================================================

document.addEventListener("DOMContentLoaded", () => {
  console.log("Content Repurposing Factory UI loaded");
  showSection("input");
});
