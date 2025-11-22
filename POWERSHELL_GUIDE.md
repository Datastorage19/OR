# 🚀 PowerShell Guide - วิธีรัน Backend Server

## สำหรับ Windows PowerShell

### วิธีที่ 1: ใช้ PowerShell Script (แนะนำ)

```powershell
cd backend
.\start_server.ps1
```

**หมายเหตุ**: ถ้า PowerShell บล็อกการรัน script ให้รันคำสั่งนี้ก่อน:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### วิธีที่ 2: ใช้คำสั่ง Python โดยตรง (ง่ายที่สุด)

```powershell
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### วิธีที่ 3: ใช้ Batch File ผ่าน PowerShell

```powershell
cd backend
cmd /c start_server.bat
```

## 🔧 แก้ไขปัญหา

### Error: "cannot be loaded because running scripts is disabled"

**วิธีแก้**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

แล้วรัน `.\start_server.ps1` อีกครั้ง

### Error: "python is not recognized"

**วิธีแก้**: 
1. ติดตั้ง Python จาก https://www.python.org/
2. ตรวจสอบว่า Python อยู่ใน PATH
3. ลองใช้ `py` แทน `python`:
   ```powershell
   py -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

### Error: "ModuleNotFoundError: No module named 'uvicorn'"

**วิธีแก้**:
```powershell
cd backend
pip install -r requirements.txt
```

## ✅ ตรวจสอบว่า Server ทำงาน

เมื่อรันสำเร็จ คุณจะเห็น:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

เปิด browser ไปที่: **http://localhost:8000/docs**

