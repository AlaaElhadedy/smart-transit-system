@echo off
echo Starting Smart Transit System Pipeline...
start cmd /k "python consumer.py"
timeout /t 3
start cmd /k "python producer.py"
timeout /t 3
start cmd /k "python -m streamlit run dashboard.py"
echo System is fully running!
