@echo off
rem Serves the site locally (needed for PDF-making in Build a paper) and opens it.
cd /d "%~dp0site"
start "" http://localhost:8793/index.html
python -m http.server 8793
