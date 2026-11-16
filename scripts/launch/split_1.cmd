@echo off
cd /d "C:\Usersbdulhamid batayhi\Desktopi-isotherm-thermo"
set OMP_NUM_THREADS=1
"C:\Usersbdulhamid batayhi\Desktopi-mof-cof-dynamics\.venv\Scripts\python.exe" scripts\domain_split.py --shard 1/3 >> logs\domain_split_1.log 2>&1
