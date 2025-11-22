# 🚀 Quick Start Guide

## ⚠️ สำคัญ: ต้องรัน Backend Server ก่อน!

Frontend จะไม่สามารถทำงานได้ถ้า Backend Server ไม่ได้รันอยู่

## ขั้นตอนการเริ่มใช้งาน

### 1. ติดตั้ง Dependencies (ครั้งแรกเท่านั้น)

```bash
cd backend
pip install -r requirements.txt
```

### 2. รัน Backend Server

#### Windows PowerShell:
```powershell
cd backend
.\start_server.ps1
```

#### Windows Command Prompt (CMD):
```cmd
cd backend
start_server.bat
```

#### Linux/Mac:
```bash
cd backend
chmod +x start_server.sh
./start_server.sh
```

#### หรือรันด้วยคำสั่งโดยตรง (ทุก OS):
```bash
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. ตรวจสอบว่า Backend ทำงาน

เปิด browser ไปที่:
- **API Docs**: http://localhost:8000/docs
- **Frontend**: http://localhost:8000/frontend

ถ้าเห็นหน้า API documentation แสดงว่า Backend ทำงานแล้ว ✅

### 4. ใช้งาน Frontend

เปิด browser ไปที่: **http://localhost:8000/frontend**

## 🔧 Troubleshooting

### Error: `ERR_CONNECTION_REFUSED`

**สาเหตุ**: Backend Server ไม่ได้รันอยู่

**วิธีแก้**:
1. ตรวจสอบว่า Terminal/Command Prompt ยังเปิดอยู่และ Backend กำลังรัน
2. ตรวจสอบว่า Port 8000 ว่าง (ไม่มี service อื่นใช้อยู่)
3. ลองรัน Backend อีกครั้ง

### Error: `ModuleNotFoundError`

**สาเหตุ**: ยังไม่ได้ติดตั้ง dependencies

**วิธีแก้**:
```bash
cd backend
pip install -r requirements.txt
```

### Port 8000 ถูกใช้งานแล้ว

**วิธีแก้**: เปลี่ยน port ในคำสั่งรัน:
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
```

แล้วแก้ไข `API_BASE` ใน `frontend/assets/app.js` เป็น `http://localhost:8001`

## 📝 หมายเหตุ

- Backend จะรันที่ **port 8000** โดย default
- ใช้ `--reload` เพื่อ auto-reload เมื่อมีการแก้ไขโค้ด
- Database จะถูกสร้างอัตโนมัติที่ `./data/logistics.db` (SQLite)
- ตรวจสอบ logs ใน Terminal เพื่อดู error messages

