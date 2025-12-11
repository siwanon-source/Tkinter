import tkinter as tk
from tkinter import ttk, filedialog, messagebox

def upload_resume():
    filepath = filedialog.askopenfilename(
        title="เลือกไฟล์เรซูเม่",
        filetypes=[("PDF Files", "*.pdf"), ("Word Files", "*.docx"), ("All Files", "*.*")]
    )
    if filepath:
        resume_var.set(filepath)

def submit_form():
    data = {
        "ชื่อ-สกุล": name_var.get(),
        "อายุ": age_var.get(),
        "วันเดือนปีเกิด": dob_var.get(),
        "เพศ": gender_var.get(),
        "อีเมล": email_var.get(),
        "เบอร์โทร": phone_var.get(),
        "ที่อยู่": address_text.get("1.0", "end").strip(),
        "ระดับการศึกษา": education_var.get(),
        "สาขา": major_var.get(),
        "ประสบการณ์ทำงาน": exp_text.get("1.0", "end").strip(),
        "ทักษะพิเศษ": skill_text.get("1.0", "end").strip(),
        "ตำแหน่งที่สมัคร": position_var.get(),
        "เรซูเม่": resume_var.get()
    }

    # ตรวจเช็คกรอกครบหรือไม่ (พื้นฐาน)
    for k, v in data.items():
        if v == "":
            messagebox.showwarning("ข้อมูลไม่ครบ", f"กรุณากรอก: {k}")
            return

    # แสดงผลสรุป (ยังไม่บันทึก DB)
    summary = "\n".join([f"{k}: {v}" for k, v in data.items()])
    messagebox.showinfo("ข้อมูลใบสมัคร", summary)

root = tk.Tk()
root.title("ฟอร์มสมัครงาน (รายละเอียดครบ)")
root.geometry("700x750")

# Variables
name_var = tk.StringVar()
age_var = tk.StringVar()
dob_var = tk.StringVar()
gender_var = tk.StringVar()
email_var = tk.StringVar()
phone_var = tk.StringVar()
education_var = tk.StringVar()
major_var = tk.StringVar()
position_var = tk.StringVar()
resume_var = tk.StringVar()

# Title
ttk.Label(root, text="ฟอร์มสมัครงาน", font=("TH Sarabun New", 26, "bold")).pack(pady=10)

form = ttk.Frame(root, padding=20)
form.pack(fill="both", expand=True)

# ----------------- Personal Info --------------------

ttk.Label(form, text="ข้อมูลส่วนตัว", font=("TH Sarabun New", 18, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=10)

# Name
ttk.Label(form, text="ชื่อ-สกุล").grid(row=1, column=0, sticky="w")
ttk.Entry(form, textvariable=name_var, width=40).grid(row=1, column=1, pady=5)

# Age
ttk.Label(form, text="อายุ").grid(row=2, column=0, sticky="w")
ttk.Entry(form, textvariable=age_var, width=20).grid(row=2, column=1, sticky="w", pady=5)

# DOB
ttk.Label(form, text="วันเดือนปีเกิด (DD/MM/YYYY)").grid(row=3, column=0, sticky="w")
ttk.Entry(form, textvariable=dob_var, width=25).grid(row=3, column=1, sticky="w", pady=5)

# Gender
ttk.Label(form, text="เพศ").grid(row=4, column=0, sticky="w")
gender_frame = ttk.Frame(form)
gender_frame.grid(row=4, column=1, pady=5, sticky="w")
ttk.Radiobutton(gender_frame, text="ชาย", value="ชาย", variable=gender_var).pack(side="left", padx=5)
ttk.Radiobutton(gender_frame, text="หญิง", value="หญิง", variable=gender_var).pack(side="left", padx=5)
ttk.Radiobutton(gender_frame, text="อื่น ๆ", value="อื่น ๆ", variable=gender_var).pack(side="left", padx=5)

# Email
ttk.Label(form, text="อีเมล").grid(row=5, column=0, sticky="w")
ttk.Entry(form, textvariable=email_var, width=40).grid(row=5, column=1, pady=5)

# Phone
ttk.Label(form, text="เบอร์โทร").grid(row=6, column=0, sticky="w")
ttk.Entry(form, textvariable=phone_var, width=40).grid(row=6, column=1, pady=5)

# Address
ttk.Label(form, text="ที่อยู่").grid(row=7, column=0, sticky="nw")
address_text = tk.Text(form, width=40, height=5)
address_text.grid(row=7, column=1, pady=5)

# ----------------- Education --------------------

ttk.Label(form, text="ข้อมูลการศึกษา", font=("TH Sarabun New", 18, "bold")).grid(row=8, column=0, columnspan=2, sticky="w", pady=10)

ttk.Label(form, text="ระดับการศึกษา").grid(row=9, column=0, sticky="w")
ttk.Combobox(form, textvariable=education_var,
             values=["มัธยมศึกษาตอนปลาย", "ปวช.", "ปวส.", "ปริญญาตรี", "ปริญญาโท", "ปริญญาเอก"],
             width=37).grid(row=9, column=1, pady=5)

ttk.Label(form, text="สาขาวิชา").grid(row=10, column=0, sticky="w")
ttk.Entry(form, textvariable=major_var, width=40).grid(row=10, column=1, pady=5)

# ----------------- Experience --------------------

ttk.Label(form, text="ประสบการณ์ทำงาน", font=("TH Sarabun New", 18, "bold")).grid(row=11, column=0, columnspan=2, sticky="w", pady=10)

exp_text = tk.Text(form, width=40, height=5)
exp_text.grid(row=12, column=1, pady=5)
ttk.Label(form, text="รายละเอียด").grid(row=12, column=0, sticky="nw")

# ----------------- Skills --------------------

ttk.Label(form, text="ทักษะพิเศษ / ความสามารถ", font=("TH Sarabun New", 18, "bold")).grid(row=13, column=0, columnspan=2, sticky="w", pady=10)

skill_text = tk.Text(form, width=40, height=5)
skill_text.grid(row=14, column=1, pady=5)
ttk.Label(form, text="ทักษะ").grid(row=14, column=0, sticky="nw")

# ----------------- Position --------------------

ttk.Label(form, text="ตำแหน่งที่ต้องการสมัคร").grid(row=15, column=0, sticky="w")
ttk.Entry(form, textvariable=position_var, width=40).grid(row=15, column=1, pady=5)

# ----------------- Resume Upload --------------------

ttk.Label(form, text="เรซูเม่ / Portfolio").grid(row=16, column=0, sticky="w")
resume_frame = ttk.Frame(form)
resume_frame.grid(row=16, column=1, sticky="w", pady=5)

ttk.Entry(resume_frame, textvariable=resume_var, width=30).pack(side="left", padx=5)
ttk.Button(resume_frame, text="เลือกไฟล์", command=upload_resume).pack(side="left")

# ----------------- Submit Button --------------------

ttk.Button(root, text="ส่งใบสมัคร", command=submit_form, padding=10).pack(pady=20)

root.mainloop()
