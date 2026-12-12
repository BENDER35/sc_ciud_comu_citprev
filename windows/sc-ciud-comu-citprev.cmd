@echo off
rem Lanzador Windows para sc ciud comu citprev (delega en el .ps1 de esta carpeta)
setlocal
powershell -ExecutionPolicy Bypass -File "%~dp0sc-ciud-comu-citprev.ps1" %*
exit /b %ERRORLEVEL%
