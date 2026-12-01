[CmdletBinding()]
param (
    [ValidateSet("all", "build", "test", "start", "run", "help")]
    [string]$Action = "all",

    [int]$Port = 5000,

    [switch]$OpenBrowser
)

$ErrorActionPreference = "Stop"

# ============================================================
# CONSOLE FORMATTING HELPERS
# ============================================================

function Write-Header {
    param ([string]$Text)
    Write-Host ""
    Write-Host "======================================================================" -ForegroundColor Cyan
    Write-Host "  $Text" -ForegroundColor White
    Write-Host "======================================================================" -ForegroundColor Cyan
}

function Write-Success {
    param ([string]$Text)
    Write-Host "[OK] $Text" -ForegroundColor Green
}

function Write-Info {
    param ([string]$Text)
    Write-Host "[i] $Text" -ForegroundColor Cyan
}

function Write-WarningMsg {
    param ([string]$Text)
    Write-Host "[!] $Text" -ForegroundColor Yellow
}

function Write-Failure {
    param ([string]$Text)
    Write-Host "[X] $Text" -ForegroundColor Red
}

# ============================================================
# PATHS AND PYTHON DETECTION
# ============================================================

$ProjectRoot = $PSScriptRoot
Set-Location $ProjectRoot

$VenvDir = Join-Path $ProjectRoot "venv"
$VenvPython = Join-Path $VenvDir "Scripts\python.exe"
$VenvPip = Join-Path $VenvDir "Scripts\pip.exe"
$ReqFile = Join-Path $ProjectRoot "requirements.txt"

function Get-SystemPython {
    $cmd = Get-Command "python" -ErrorAction SilentlyContinue
    if (-not $cmd) {
        $cmd = Get-Command "py" -ErrorAction SilentlyContinue
    }
    if (-not $cmd) {
        Write-Failure "Python 3 was not found in your system PATH."
        Write-Host "Please install Python 3.10+ from https://www.python.org/downloads/ and check 'Add Python to PATH'."
        exit 1
    }
    return $cmd.Source
}

# ============================================================
# SUBCOMMAND: BUILD
# ============================================================

function Invoke-Build {
    Write-Header "BUILD: Setting up Environment and Database"

    # 1. Virtual Environment Check
    if (-not (Test-Path $VenvPython)) {
        Write-Info "Virtual environment not found. Creating venv at: $VenvDir ..."
        $SysPy = Get-SystemPython
        & $SysPy -m venv "$VenvDir"
        if ($LASTEXITCODE -ne 0) {
            Write-Failure "Failed to create virtual environment."
            exit 1
        }
        Write-Success "Virtual environment created."
    } else {
        Write-Success "Found existing virtual environment: $VenvDir"
    }

    # 2. Upgrade pip (optional network attempt)
    Write-Info "Verifying pip package manager..."
    try {
        & $VenvPython -m pip install --upgrade pip --retries 1 --timeout 5 --quiet 2>$null
    } catch {
        # Ignore network errors in offline/sandboxed environments
    }

    # 3. Install requirements
    if (Test-Path $ReqFile) {
        Write-Info "Checking dependencies from requirements.txt..."
        $installOutput = & $VenvPython -m pip install -r "$ReqFile" --retries 1 --timeout 5 --quiet 2>&1
        if ($LASTEXITCODE -ne 0) {
            # Check if required packages are already satisfied locally
            & $VenvPython -c "import flask, werkzeug, google.genai" 2>$null
            if ($LASTEXITCODE -eq 0) {
                Write-Success "All core dependencies are satisfied (offline mode)."
            } else {
                Write-WarningMsg "Pip could not reach remote PyPI, and some packages may be missing."
                Write-Host $installOutput -ForegroundColor DarkGray
            }
        } else {
            Write-Success "Dependencies successfully installed and verified."
        }
    } else {
        Write-WarningMsg "No requirements.txt found at: $ReqFile"
    }

    # 4. Initialize Database
    Write-Info "Initializing SQLite database schema and migrations..."
    $dbInitScript = Join-Path $ProjectRoot "database\database.py"
    & $VenvPython $dbInitScript
    if ($LASTEXITCODE -ne 0) {
        Write-Failure "Database initialization failed."
        exit 1
    }
    Write-Success "Database initialized successfully (database/interviewbuddy.db)."
}

# ============================================================
# SUBCOMMAND: TEST
# ============================================================

function Invoke-Test {
    Write-Header "TEST: Running Automated Test Suite"

    if (-not (Test-Path $VenvPython)) {
        Write-WarningMsg "Virtual environment not found. Running build first..."
        Invoke-Build
    }

    $TestPath = Join-Path $ProjectRoot "tests\test_app.py"
    if (-not (Test-Path $TestPath)) {
        Write-Failure "Test suite file not found at: $TestPath"
        exit 1
    }

    Write-Info "Executing unit and integration tests..."
    & $VenvPython -m unittest discover -s "tests" -p "test_*.py" -v

    if ($LASTEXITCODE -ne 0) {
        Write-Failure "One or more tests failed. Please review the output above."
        exit $LASTEXITCODE
    } else {
        Write-Success "All tests passed cleanly!"
    }
}

# ============================================================
# SUBCOMMAND: START / RUN
# ============================================================

function Invoke-Start {
    Write-Header "START: Launching InterviewBuddy Server"

    if (-not (Test-Path $VenvPython)) {
        Write-WarningMsg "Virtual environment not found. Running build first..."
        Invoke-Build
    }

    # Check and load .env file if present
    $dotEnvFile = Join-Path $ProjectRoot ".env"
    if (Test-Path $dotEnvFile) {
        Get-Content $dotEnvFile | ForEach-Object {
            $line = $_.Trim()
            if ($line -and -not $line.StartsWith("#") -and $line.Contains("=")) {
                $parts = $line.Split("=", 2)
                $k = $parts[0].Trim()
                $v = $parts[1].Trim().Trim("'").Trim('"')
                if ($k -and -not [System.Environment]::GetEnvironmentVariable($k, "Process")) {
                    [System.Environment]::SetEnvironmentVariable($k, $v, "Process")
                }
            }
        }
    }

    # Check for Gemini API Key
    $ApiKey = $env:GEMINI_API_KEY
    if (-not $ApiKey) {
        $ApiKey = $env:GOOGLE_API_KEY
    }

    if ($ApiKey) {
        Write-Success "AI Provider : Gemini API key detected (Full Generative AI mode active)."
    } else {
        Write-WarningMsg "AI Provider : No GEMINI_API_KEY found in environment or .env file."
        Write-Host "              Running in Offline Expert Fallback mode." -ForegroundColor Yellow
        Write-Host "              To enable live Gemini AI: add GEMINI_API_KEY=your_key to .env" -ForegroundColor DarkGray
    }

    $Url = "http://127.0.0.1:$Port"
    Write-Info "Server Address : $Url"
    Write-Info "Press Ctrl+C in this terminal window to stop the server."
    Write-Host ""

    if ($OpenBrowser) {
        Start-Process $Url
    }

    # Set Port environment variable for Flask
    $env:FLASK_RUN_PORT = $Port

    # Launch Flask application
    & $VenvPython "app.py"
}

# ============================================================
# SUBCOMMAND: HELP
# ============================================================

function Show-Help {
    Write-Header "InterviewBuddy PowerShell CLI Help"
    Write-Host "Usage: .\run.ps1 [-Action action] [-Port port] [-OpenBrowser]"
    Write-Host ""
    Write-Host "Available Actions:"
    Write-Host "  all    : Run build, execute tests, and launch the server (default)."
    Write-Host "  build  : Create venv, install requirements, and initialize the database."
    Write-Host "  test   : Execute automated unit and integration tests."
    Write-Host "  start  : Launch the Flask development server."
    Write-Host "  run    : Alias for 'start'."
    Write-Host "  help   : Display this help message."
    Write-Host ""
    Write-Host "Examples:"
    Write-Host "  .\run.ps1                     # Complete lifecycle (build -> test -> start)"
    Write-Host "  .\run.ps1 -Action build       # Only build and setup dependencies"
    Write-Host "  .\run.ps1 -Action test        # Only run tests"
    Write-Host "  .\run.ps1 -Action start       # Launch server at default port (5000)"
    Write-Host "  .\run.ps1 start -OpenBrowser  # Launch server and open browser automatically"
    Write-Host ""
}

# ============================================================
# MAIN DISPATCHER
# ============================================================

switch ($Action.ToLower()) {
    "build" {
        Invoke-Build
    }
    "test" {
        Invoke-Test
    }
    "start" {
        Invoke-Start
    }
    "run" {
        Invoke-Start
    }
    "help" {
        Show-Help
    }
    "all" {
        Invoke-Build
        Invoke-Test
        Invoke-Start
    }
    default {
        Show-Help
    }
}
