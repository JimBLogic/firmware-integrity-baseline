@echo off
setlocal EnableExtensions DisableDelayedExpansion
rem Fixed fictional exercises only. No installation or real device access.
if not "%~1"=="" goto unexpected_args
if not "%1"=="" goto unexpected_args

rem Suppress install-on-demand and diagnostic modes of the Python launchers.
rem Legacy: https://docs.python.org/3.12/using/windows.html
rem Manager: https://docs.python.org/3/using/windows.html
set "PYLAUNCHER_ALLOW_INSTALL="
set "PYLAUNCHER_ALWAYS_INSTALL="
set "PYLAUNCHER_DRYRUN="
set "PYLAUNCHER_DEBUG="
set "PYTHON_MANAGER_AUTOMATIC_INSTALL=false"
set "NoDefaultCurrentDirectoryInExePath=1"
rem Keep caller-only Python path/interactive settings out of test subprocesses.
set "PYTHONHOME="
set "PYTHONPATH="
set "PYTHONSTARTUP="
set "PYTHONINSPECT="
set "PYTHONUSERBASE="
set "PYTHONNOUSERSITE=1"
set "PYTHONSAFEPATH=1"
set "ERRORLEVEL="

rem Check an already installed runtime; do not invoke a Python Store alias.
where.exe py.exe >nul 2>nul
if not "%errorlevel%"=="0" goto missing_python
rem The legacy and current managers support -0 to list installed runtimes.
rem If there is no listed standard 3.12 runtime, do not request one.
py.exe -0 2>nul | "%SystemRoot%\System32\findstr.exe" /r /c:"-V:3\.12" /c:"-3\.12" >nul
if not "%errorlevel%"=="0" goto missing_python
py.exe -3.12 -I -B -c "import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) else 1)" >nul 2>nul
if not "%errorlevel%"=="0" goto missing_python

>&2 echo Running fictional case tests. / Comprobando casos ficticios.
py.exe -3.12 -I -B -m unittest discover -s "%~dp0." -p test_cases.py -v
if not "%errorlevel%"=="0" goto failed_tests

rem JSON goes to stdout. No cd or caller environment changes.
py.exe -3.12 -I -B "%~dp0cases.py"
exit /b %errorlevel%

:unexpected_args
>&2 echo This launcher accepts no arguments. / Este lanzador no admite argumentos.
exit /b 2

:missing_python
>&2 echo Python 3.12 with the py launcher is required. Install it separately from https://www.python.org/downloads/.
>&2 echo Se necesita Python 3.12 con el lanzador py. Instalalo por separado desde https://www.python.org/downloads/.
exit /b 3

:failed_tests
>&2 echo Tests failed; no report produced. / Fallaron las pruebas; no se genera informe.
exit /b 1
