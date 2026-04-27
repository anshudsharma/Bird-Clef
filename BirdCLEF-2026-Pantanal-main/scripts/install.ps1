param (
    [Parameter(Mandatory=$true, ValueFromRemainingArguments=$true)]
    [string[]]$packages
)

foreach ($pkg in $packages) {
    Write-Host "📦 Attempting to install: $pkg..." -ForegroundColor Yellow
    
    pip install $pkg

    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ $pkg is ready!" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to install $pkg" -ForegroundColor Red
    }
}

pip freeze > requirements.txt
Write-Host "🚀 All done! requirements.txt is updated." -ForegroundColor Cyan