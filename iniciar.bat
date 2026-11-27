@echo off
REM ============================================================
REM  StudyPlan - inicia o site com um clique (Windows)
REM  Na primeira vez: cria o ambiente e instala as dependencias.
REM  Depois: so liga o site e abre o navegador.
REM ============================================================
cd /d "%~dp0"
title StudyPlan

set PY=python
where python >nul 2>nul
if errorlevel 1 set PY=py
where %PY% >nul 2>nul
if errorlevel 1 (
    echo.
    echo [ERRO] Python nao encontrado.
    echo Instale em https://www.python.org/downloads/ marcando "Add Python to PATH"
    echo e abra este arquivo de novo.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\activate.bat" (
    echo Criando o ambiente virtual .venv ^(so na primeira vez^)...
    %PY% -m venv .venv
)

call ".venv\Scripts\activate.bat"

echo Conferindo as dependencias...
python -m pip install -q --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
    echo [ERRO] Nao foi possivel instalar as dependencias. Confira a internet.
    pause
    exit /b 1
)

if not exist ".env" (
    copy ".env.example" ".env" >nul
    echo Arquivo .env criado a partir do .env.example.
)

echo.
echo ============================================================
echo  StudyPlan ligado em http://127.0.0.1:5000
echo  Conta de demonstracao: demo@studyplan.com / demo123
echo  Para desligar: feche esta janela ou aperte Ctrl + C
echo ============================================================
echo.

REM Abre o navegador 3 segundos depois (tempo do servidor subir)
start "" cmd /c "timeout /t 3 >nul & start http://127.0.0.1:5000"

python -m flask --app main run --debug
pause
