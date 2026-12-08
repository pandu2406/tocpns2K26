@echo off
title CAT SKD CPNS 2026 - Local & LAN Wi-Fi Server
cd /d "%~dp0"
echo Menyalakan server Tryout SKD CAT (lokal & LAN Wi-Fi) di port 3080 ...
start "" http://localhost:3080
node server.mjs
pause
