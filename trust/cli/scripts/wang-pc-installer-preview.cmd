@echo off
rem Optional wrapper; no installation or privilege elevation.
"%~dp0wang-pc-installer-preview.exe" %*
exit /b %errorlevel%
