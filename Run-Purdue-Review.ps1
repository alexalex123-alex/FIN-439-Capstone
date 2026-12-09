$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$secureKey = Read-Host 'Paste your Purdue API key (hidden)' -AsSecureString
try {
    $env:GENAI_API_KEY = ([System.Net.NetworkCredential]::new('', $secureKey).Password).Trim()
    py .\ai_review.py --purdue
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'The review stopped. Tell Codex the run finished so it can inspect the saved evidence.'
    }
}
finally {
    Remove-Item Env:GENAI_API_KEY -ErrorAction SilentlyContinue
    Remove-Variable secureKey -ErrorAction SilentlyContinue
}
