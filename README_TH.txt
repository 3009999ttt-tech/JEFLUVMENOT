JEFLUVMENOT - GitHub Actions build package
===========================================

แพ็กเกจนี้เตรียม workflow ให้ GitHub สร้างไฟล์ JEFLUVMENOT.exe บน Windows runner
ผู้ใช้ไม่ต้องติดตั้ง Python หรือโปรแกรมเขียนโค้ดในคอมของตัวเอง

วิธีทำ (ต้องมีบัญชี GitHub ก่อน)
---------------------------------
1. สมัคร/เข้าสู่ระบบที่ https://github.com ด้วยอีเมลของคุณ
2. กดปุ่ม + มุมขวาบน > New repository
3. ตั้งชื่อ repository ว่า JEFLUVMENOT แล้วเลือก Public หรือ Private จากนั้นกด Create repository
4. ในหน้า repository กด Add file > Upload files
5. แตก ZIP นี้ในคอม แล้วลากไฟล์และโฟลเดอร์ทั้งหมดข้างในขึ้นไป
   สำคัญ: ต้องอัปโหลดโฟลเดอร์ .github ด้วย (ภายในมี workflows/build-windows.yml)
6. กด Commit changes
7. เปิดแท็บ Actions > Build JEFLUVMENOT for Windows
8. รอ workflow ทำงานจนเป็นสีเขียว แล้วเปิดรายการงานที่สำเร็จ
9. เลื่อนลงไปที่ Artifacts แล้วกด JEFLUVMENOT-Windows-EXE เพื่อดาวน์โหลด
10. แตก ZIP ที่ดาวน์โหลด จะได้ JEFLUVMENOT.exe

หมายเหตุสำคัญ
--------------
- Workflow สร้าง EXE ด้วย PyInstaller บน Windows GitHub-hosted runner โดยใช้ --uac-admin
  ดังนั้นเมื่อเปิด EXE Windows จะขอสิทธิ์ Administrator (กด Yes หากต้องการใช้ฟังก์ชันปรับแต่ง)
- GitHub Actions อาจต้องเปิดใช้งาน Actions ใน repository ก่อน
- ไฟล์นี้เป็นโปรเจกต์สำหรับ Build ไม่ใช่ EXE ที่คอมไพล์แล้ว
- แอปเวอร์ชันปัจจุบันยังไม่มีระบบ License Key/ผูกเครื่อง/ขอ Re-Key
- แอปยังไม่มีการทดสอบบนเครื่องจริงของผู้ใช้ และไม่มีการรับประกัน FPS หรือ Ping เพิ่มขึ้น
- การตั้งค่า Network จะเปลี่ยนเฉพาะค่าที่ไดรเวอร์แสดงว่ารองรับเท่านั้น
- ไม่ปรับ RAM และไม่ลบแคช FiveM
- อย่าอัปโหลดรหัสผ่าน, License Key หรือข้อมูลส่วนตัวลง repository
