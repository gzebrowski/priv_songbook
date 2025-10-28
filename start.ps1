# add 'C:\ProgramData\chocolatey\bin' to $Env:Path if not already present
$chocoPath = 'C:\ProgramData\chocolatey\bin'
if (-not ($Env:Path -split ';' | Where-Object { $_ -eq $chocoPath })) {
    $Env:Path += ";$chocoPath"
}
# Install wkhtmltopdf if not already installed
if (-not (Get-Command wkhtmltopdf -ErrorAction SilentlyContinue)) {
    choco install wkhtmltopdf -y
}
