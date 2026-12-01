@echo off
cd /d "%~dp0"
echo Verification et lancement de l'application ONCFM...

if exist ".venvP12\Scripts\python.exe" (
    ".venvP12\Scripts\python.exe" -m streamlit run app_streamlit.py
) else (
    echo Installation automatique des librairies sur cet ordinateur...
    python -m pip install -r Duboc_Damien_7_requirements_112026.txt
    python -m streamlit run Duboc_Damien_2_app_streamlit_112026.py
)
pause