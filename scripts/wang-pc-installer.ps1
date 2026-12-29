# Optional wrapper; no install privileges, no policy changes or alternate provider.
& (Join-Path $PSScriptRoot 'wang-pc-installer.exe') @args
exit $LASTEXITCODE
