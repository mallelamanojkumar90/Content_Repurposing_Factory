# PowerShell Installation Script for Content Repurposing Factory
# This script automates the setup process

Write-Host "🏭 Content Repurposing Factory - Automated Setup" -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Cyan

# Check if UV is installed
Write-Host "`n📦 Checking for UV..." -ForegroundColor Yellow
$uvInstalled = Get-Command uv -ErrorAction SilentlyContinue

if (-not $uvInstalled) {
    Write-Host "❌ UV not found. Installing UV..." -ForegroundColor Red
    powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
    Write-Host "✅ UV installed successfully!" -ForegroundColor Green
} else {
    Write-Host "✅ UV is already installed" -ForegroundColor Green
}

# Check Python version
Write-Host "`n🐍 Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "Found: $pythonVersion" -ForegroundColor Cyan

if ($pythonVersion -match "3\.14") {
    Write-Host "⚠️  Warning: Python 3.14 detected. Some packages may not have pre-built wheels." -ForegroundColor Yellow
    Write-Host "   Recommended: Use Python 3.11 or 3.12 for best compatibility." -ForegroundColor Yellow
    
    $response = Read-Host "`nDo you want to continue with Python 3.14? (y/n)"
    if ($response -ne 'y') {
        Write-Host "`n💡 To use a different Python version:" -ForegroundColor Cyan
        Write-Host "   uv venv --python 3.11" -ForegroundColor White
        Write-Host "   .venv\Scripts\activate" -ForegroundColor White
        Write-Host "   Then run this script again." -ForegroundColor White
        exit
    }
}

# Check if virtual environment exists
Write-Host "`n🔧 Setting up virtual environment..." -ForegroundColor Yellow

if (Test-Path ".venv") {
    Write-Host "✅ Virtual environment already exists" -ForegroundColor Green
} else {
    Write-Host "Creating virtual environment..." -ForegroundColor Cyan
    uv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Virtual environment created" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
}

# Activate virtual environment
Write-Host "`n⚡ Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

# Install dependencies
Write-Host "`n📥 Installing dependencies..." -ForegroundColor Yellow
Write-Host "This may take a few minutes..." -ForegroundColor Cyan

uv pip install -r requirements.txt --prerelease=allow

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Dependencies installed successfully!" -ForegroundColor Green
} else {
    Write-Host "❌ Failed to install some dependencies" -ForegroundColor Red
    Write-Host "`n💡 Try installing packages individually:" -ForegroundColor Yellow
    Write-Host "   uv pip install pydantic python-dotenv youtube-transcript-api --prerelease=allow" -ForegroundColor White
    Write-Host "   uv pip install langchain langchain-openai langchain-community --prerelease=allow" -ForegroundColor White
    Write-Host "   uv pip install crewai crewai-tools --prerelease=allow" -ForegroundColor White
    exit 1
}

# Check if .env exists
Write-Host "`n🔐 Checking environment configuration..." -ForegroundColor Yellow

if (Test-Path ".env") {
    Write-Host "✅ .env file already exists" -ForegroundColor Green
} else {
    if (Test-Path ".env.example") {
        Copy-Item ".env.example" ".env"
        Write-Host "✅ Created .env file from template" -ForegroundColor Green
        Write-Host "⚠️  IMPORTANT: Edit .env and add your OPENAI_API_KEY" -ForegroundColor Yellow
    } else {
        Write-Host "⚠️  .env.example not found" -ForegroundColor Yellow
    }
}

# Verify installation
Write-Host "`n🧪 Verifying installation..." -ForegroundColor Yellow

$verifyCommands = @(
    @{Name="CrewAI"; Command="import crewai; print('✅ CrewAI:', crewai.__version__)"},
    @{Name="LangChain"; Command="from langchain_openai import ChatOpenAI; print('✅ LangChain OpenAI: OK')"},
    @{Name="YouTube API"; Command="from youtube_transcript_api import YouTubeTranscriptApi; print('✅ YouTube Transcript API: OK')"}
)

$allPassed = $true
foreach ($test in $verifyCommands) {
    $result = python -c $test.Command 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host $result -ForegroundColor Green
    } else {
        Write-Host "❌ $($test.Name) verification failed" -ForegroundColor Red
        $allPassed = $false
    }
}

# Final summary
Write-Host "`n" + ("=" * 60) -ForegroundColor Cyan
if ($allPassed) {
    Write-Host "🎉 Setup completed successfully!" -ForegroundColor Green
    Write-Host "`n📝 Next steps:" -ForegroundColor Cyan
    Write-Host "   1. Edit .env and add your OPENAI_API_KEY" -ForegroundColor White
    Write-Host "   2. Run: python content_repurposing_factory.py" -ForegroundColor White
    Write-Host "   3. Or: python example_usage.py" -ForegroundColor White
} else {
    Write-Host "⚠️  Setup completed with some issues" -ForegroundColor Yellow
    Write-Host "   Please check the errors above and refer to INSTALLATION_GUIDE.md" -ForegroundColor White
}
Write-Host ("=" * 60) -ForegroundColor Cyan
