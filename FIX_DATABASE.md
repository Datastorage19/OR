# 🔧 แก้ไขปัญหา Database Connection

## ปัญหา

ระบบพยายามเชื่อมต่อ PostgreSQL แต่ไม่มี server รันอยู่

## วิธีแก้ไข

### วิธีที่ 1: ใช้ Script ที่แก้ไขแล้ว (แนะนำ)

รัน `start_server.ps1` หรือ `start_server.bat` ซึ่งจะ override DATABASE_URL อัตโนมัติ

### วิธีที่ 2: ตั้งค่า Environment Variable ใน PowerShell

```powershell
cd backend
$env:DATABASE_URL = "sqlite:///./data/logistics.db"
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### วิธีที่ 3: ตั้งค่า Environment Variable ใน Command Prompt

```cmd
cd backend
set DATABASE_URL=sqlite:///./data/logistics.db
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### วิธีที่ 4: ลบ Environment Variable (ถ้าต้องการ)

#### PowerShell:
```powershell
Remove-Item Env:\DATABASE_URL
```

#### Command Prompt:
```cmd
set DATABASE_URL=
```

## หมายเหตุ

- สำหรับ local development ใช้ SQLite (ไม่ต้อง setup database server)
- สำหรับ production ใช้ PostgreSQL (ตั้ง DATABASE_URL ใน environment)
- Database file จะอยู่ที่ `./data/logistics.db`

