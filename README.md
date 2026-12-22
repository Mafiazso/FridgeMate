# FridgeMate

โปรเจกต์เริ่มต้นสำหรับเก็บข้อมูลเมนูอาหารจากหน้าเว็บ เพื่อนำไปพัฒนาระบบค้นหาจากวัตถุดิบในตู้เย็นในอนาคต

ตอนนี้มีเฉพาะ Python และ Beautiful Soup สำหรับอ่านข้อมูลสูตรอาหารแบบ JSON-LD (schema.org Recipe) พร้อมบันทึกเป็น JSON ยังไม่มีระบบค้นหา ฐานข้อมูล หรือหน้าเว็บ

## เริ่มใช้งานบน Windows

ติดตั้ง Python 3.10 ขึ้นไป แล้วเปิด PowerShell ที่โฟลเดอร์นี้

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## ทดลองแบบออฟไลน์

```powershell
.\.venv\Scripts\python.exe -m fridgemate --html examples/recipe.html
Get-Content -Encoding utf8 data/recipe.json
```

ไฟล์ตัวอย่างเป็น HTML ที่สร้างขึ้นเพื่อฝึกอ่านข้อมูล ผลลัพธ์มี `name`, `ingredients` และ `source_url`

## อ่านจากเว็บ

```powershell
.\.venv\Scripts\python.exe -m fridgemate --url "https://www.bbcgoodfood.com/recipes/easy-pancakes" --output data/pancakes.json
```

คำสั่งตรวจ `robots.txt` ก่อนส่งคำขอไปยังหน้าสูตร หากเว็บไม่อนุญาตหรือเข้าถึงไม่ได้ โปรแกรมจะแสดงข้อผิดพลาด เว็บไซต์อาจเปลี่ยนรูปแบบหรือไม่เปิดให้ดึงข้อมูล ตรวจเงื่อนไขการใช้งานของเว็บไซต์และสิทธิ์ในการนำข้อมูลไปใช้ก่อนเสมอ หลีกเลี่ยงการส่งคำขอถี่ ๆ และอย่าข้ามข้อจำกัดการเข้าถึง

ตัวแยกข้อมูลรองรับหน้าเว็บที่มี JSON-LD ชนิด Recipe เท่านั้น หากเว็บใช้ HTML รูปแบบอื่น สามารถเพิ่มตัวแยกใน `fridgemate/scraper.py` ได้

## ทดสอบ

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## โครงสร้าง

```text
fridgemate/       โค้ดอ่านข้อมูลและคำสั่ง CLI
examples/         HTML สำหรับฝึกแบบออฟไลน์
tests/            ชุดทดสอบ
data/             ไฟล์ JSON ที่ส่งออก
requirements.txt  Python dependencies
```

## แนวทางต่อยอด

1. เพิ่มการแปลงชื่อวัตถุดิบ เช่น แยกปริมาณและหน่วย แล้วทำชื่อให้เป็นมาตรฐาน
2. เพิ่มการจัดอันดับเมนูตามวัตถุดิบที่มีและที่ขาด
3. ใช้ Node.js กับ Express ทำ API และเก็บเมนูกับวัตถุดิบใน PostgreSQL
4. ใช้ React หรือ Next.js ทำหน้ากรอกวัตถุดิบและแสดงเมนู โดย Next.js ใช้ React เป็นพื้นฐาน

ไฟล์ JSON ใช้เป็นข้อมูลตั้งต้นสำหรับนำเข้า PostgreSQL ได้ในภายหลัง
