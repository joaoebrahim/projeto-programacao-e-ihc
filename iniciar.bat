@echo off
REM ============================================================
REM  StudyPlan - inicia o site com um clique (Windows)
REM  Na primeira vez: cria o ambiente e instala as dependencias.
REM  Depois: so liga o site e abre o navegador.
REM ============================================================
cd /d "%~dp0"
title StudyPlan
echo Pasta do projeto: %CD%
echo.

REM 1. Acha um Python que funcione de verdade
REM    (o "python" da Microsoft Store e so um atalho e nao serve)
set "PY="
python --version >nul 2>&1 && set "PY=python"
if not defined PY py -3 --version >nul 2>&1 && set "PY=py -3"
if not defined PY (
    echo [ERRO] Python nao encontrado.
    echo Instale em https://www.python.org/downloads/
    echo IMPORTANTE: marque a opcao "Add Python to PATH" na instalacao.
    echo Depois feche esta janela e abra o iniciar.bat de novo.
    echo.
    pause
    exit /b 1
)
for /f "delims=" %%v in ('%PY% --version 2^>^&1') do echo Usando %%v

REM 2. Cria o ambiente virtual (so na primeira vez)
if not exist ".venv\Scripts\python.exe" (
    echo Criando o ambiente virtual .venv...
    %PY% -m venv .venv
)
if not exist ".venv\Scripts\python.exe" (
    echo [ERRO] Nao foi possivel criar o ambiente virtual .venv
    pause
    exit /b 1
)

REM 3. Instala as dependencias (usa o Python do .venv direto, sem "activate")
echo Conferindo as dependencias...
".venv\Scripts\python.exe" -m pip install -q --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
    echo [ERRO] Nao foi possivel instalar as dependencias. Confira a internet.
    pause
    exit /b 1
)

REM 4. Cria o .env na primeira vez
if not exist ".env" copy ".env.example" ".env" >nul

echo.
echo ============================================================
echo  StudyPlan ligado em http://127.0.0.1:5000
echo  Conta de demonstracao: demo@studyplan.com / demo123
echo  Para desligar: feche esta janela ou aperte Ctrl + C
echo ============================================================
echo.

REM 5. Abre o navegador 3 segundos depois e liga o site
start "" cmd /c "timeout /t 3 >nul & start http://127.0.0.1:5000"
".venv\Scripts\python.exe" -m flask --app main run --debug
pause
