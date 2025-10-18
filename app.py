
from flask import Flask, request, render_template_string, send_file
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)

form_html = """
<!DOCTYPE html>
<html>
<head>
    <title>OT Request Form</title>
    <style>
        body { font-family: Arial; margin: 40px; }
        input, textarea { width: 100%; padding: 8px; margin: 5px 0; }
        label { font-weight: bold; }
        button { padding: 10px 20px; margin-top: 10px; }
    </style>
</head>
<body>
    <h2>แบบฟอร์มขออนุมัติ OT</h2>
    <form method="POST">
        <label>ชื่อ-นามสกุล:</label><input name="fullname" required>
        <label>รหัสพนักงาน:</label><input name="employee_id" required>
        <label>กะ:</label><input name="shift">
        <label>แผนก:</label><input name="department">
        <label>จำนวนชั่วโมง OT:</label><input name="ot_hours" type="number" required>
        <label>เหตุผล:</label><textarea name="reason"></textarea>
        <label>ลงชื่อพนักงาน:</label><input name="employee_signature">
        <label>หัวหน้างานอนุมัติ:</label><input name="supervisor_signature">
        <label>ผู้ตรวจสอบ:</label><input name="reviewer_signature">
        <label>ผู้อนุมัติ:</label><input name="approver_signature">
        <button type="submit">ส่งคำขอ</button>
    </form>
    {% if file_url %}
        <p>✅ บันทึกข้อมูลเรียบร้อยแล้ว: <a href="{{ file_url }}">ดาวน์โหลดไฟล์ Excel</a></p>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def ot_form():
    file_url = None
    if request.method == 'POST':
        data = {
            'ชื่อ-นามสกุล': request.form['fullname'],
            'รหัสพนักงาน': request.form['employee_id'],
            'กะ': request.form['shift'],
            'แผนก': request.form['department'],
            'จำนวนชั่วโมง OT': request.form['ot_hours'],
            'เหตุผล': request.form['reason'],
            'ลงชื่อพนักงาน': request.form['employee_signature'],
            'หัวหน้างานอนุมัติ': request.form['supervisor_signature'],
            'ผู้ตรวจสอบ': request.form['reviewer_signature'],
            'ผู้อนุมัติ': request.form['approver_signature'],
            'วันที่ส่งคำขอ': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        df = pd.DataFrame([data])
        filename = f"ot_request_{data['รหัสพนักงาน']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        filepath = os.path.join(os.getcwd(), filename)
        df.to_excel(filepath, index=False)
        file_url = f"/download/{filename}"
    return render_template_string(form_html, file_url=file_url)

@app.route('/download/<filename>')
def download_file(filename):
    return send_file(filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
