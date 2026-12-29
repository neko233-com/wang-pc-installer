@echo off
rem Optional wrapper; no installation or privilege elevation.
"%~dp0wang-pc-installer.exe" %*
exit /b %errorlevel%
