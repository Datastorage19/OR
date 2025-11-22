# TBR Logistics Backend

## การติดตั้ง

1. ติดตั้ง Python dependencies:
```bash
pip install -r requirements.txt
```

## การรัน Backend Server

### Windows PowerShell:
```powershell
.\start_server.ps1
```

### Windows Command Prompt (CMD):
```cmd
start_server.bat
```

### Linux/Mac:
```bash
chmod +x start_server.sh
./start_server.sh
```

### หรือรันด้วยคำสั่งโดยตรง (ทุก OS):
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## การเข้าถึง

- Backend API: http://localhost:8000
- Frontend: http://localhost:8000/frontend
- API Docs: http://localhost:8000/docs

## หมายเหตุ

- Server จะรันที่ port 8000
- ใช้ `--reload` เพื่อ auto-reload เมื่อมีการแก้ไขโค้ด
- Database จะถูกสร้างอัตโนมัติที่ `./data/logistics.db` (SQLite)

