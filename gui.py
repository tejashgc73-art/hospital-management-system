import tkinter as tk
from tkinter import ttk, messagebox
from doctor import Doctor
from patient import Patient
from admin import Admin

class HospitalGUI:
    def __init__(self, root):
        self.root = root
        self.root.withdraw()  
        self.admin = Admin("admin", "123", "London")
        
        self.doctors = self.load_doctors()
        self.patients = self.load_patients()
        self.discharged_patients = self.load_discharged()
        self.show_login()

   
    def load_doctors(self):
        docs = []
        try:
            with open("doctors.txt", "r") as f:
                for line in f:
                    parts = line.strip().split("|")
                    if len(parts) >= 3:
                        docs.append(Doctor(parts[0], parts[1], parts[2]))
        except FileNotFoundError:
            pass
        return docs

    def load_patients(self):
        pats = []
        try:
            with open("patients.txt", "r") as f:
                for line in f:
                    parts = line.strip().split("|")
                    if len(parts) >= 6:
                        p = Patient(parts[0], parts[1], int(parts[2]), parts[3], parts[4])
                        p.link(parts[5]) 
                        if len(parts) > 6 and parts[6]: 
                            for s in parts[6].split(","):
                                if s: p.add_symptom(s)
                        pats.append(p)
        except FileNotFoundError:
            pass
        return pats

    def load_discharged(self):
        disc = []
        try:
            with open("discharged_patients.txt", "r") as f:
                for line in f:
                    parts = line.strip().split("|")
                    if len(parts) >= 6:
                        p = Patient(parts[0], parts[1], int(parts[2]), parts[3], parts[4])
                        p.link(parts[5])
                        disc.append(p)
        except FileNotFoundError:
            pass
        return disc

    # --- Login System ---
    def show_login(self):
        self.login_win = tk.Toplevel()
        self.login_win.title("Hospital Admin Login")
        self.login_win.geometry("300x150")
        
        tk.Label(self.login_win, text="Username:").pack(pady=5)
        self.user_entry = tk.Entry(self.login_win)
        self.user_entry.pack()
        self.user_entry.insert(0, "admin") 

        tk.Label(self.login_win, text="Password:").pack(pady=5)
        self.pass_entry = tk.Entry(self.login_win, show="*")
        self.pass_entry.pack()
        self.pass_entry.insert(0, "123") 

        tk.Button(self.login_win, text="Login", command=self.perform_login).pack(pady=10)
        
        self.login_win.protocol("WM_DELETE_WINDOW", self.root.quit)

    def perform_login(self):
        saved_user = self.admin._Admin__username
        saved_pass = self.admin._Admin__password
        
        if self.user_entry.get() == saved_user and self.pass_entry.get() == saved_pass:
            self.login_win.destroy()
            self.root.deiconify() 
            self.setup_main_window()
        else:
            messagebox.showerror("Error", "Invalid Username or Password")

   
    def setup_main_window(self):
        self.root.title("Hospital Management System")
        self.root.geometry("1000x650")

       
        sidebar = tk.Frame(self.root, width=200, bg="#f0f0f0")
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        
        
        self.content_frame = tk.Frame(self.root, bg="white")
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

       
        buttons = [
            ("Doctor Management", self.doctor_management_ui), # Changed from View List
            ("View Patients", self.view_patients),
            ("Discharged Patients", self.view_discharged),
            ("Register Patient", self.register_patient_ui),
            ("Assign Doctor", self.assign_doctor_ui),
            ("Discharge Patient", self.discharge_patient_ui),
            ("Add Symptoms", self.add_symptoms_ui),
            ("Relocate Patient", self.relocate_patient_ui),
            ("Family Report", self.family_report_ui),
            ("Management Report", self.management_report),
            ("Update Admin Info", self.update_admin_ui),
            ("Save & Exit", self.save_and_exit)
        ]

        tk.Label(sidebar, text="MENU", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

        for btn_text, cmd in buttons:
            tk.Button(sidebar, text=btn_text, command=cmd, width=20, anchor="w").pack(pady=2, padx=10)

       
        self.doctor_management_ui()

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    
    def doctor_management_ui(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Doctor Management", font=("Arial", 16, "bold")).pack(pady=10)

        
        list_frame = tk.Frame(self.content_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10)

   
        cols = ("First Name", "Surname", "Speciality")
        tree = ttk.Treeview(list_frame, columns=cols, show="headings")
        for col in cols:
            tree.heading(col, text=col)
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

       
        def refresh_list():
            for item in tree.get_children():
                tree.delete(item)
            for doc in self.doctors:
                tree.insert("", tk.END, values=(doc.get_first_name(), doc.get_surname(), doc.get_speciality()))
        
        refresh_list()

     
        form_frame = tk.Frame(self.content_frame, bg="#eee", pady=10)
        form_frame.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(form_frame, text="First Name:", bg="#eee").grid(row=0, column=0, padx=5)
        fn_entry = tk.Entry(form_frame)
        fn_entry.grid(row=0, column=1, padx=5)

        tk.Label(form_frame, text="Surname:", bg="#eee").grid(row=0, column=2, padx=5)
        sn_entry = tk.Entry(form_frame)
        sn_entry.grid(row=0, column=3, padx=5)

        tk.Label(form_frame, text="Speciality:", bg="#eee").grid(row=0, column=4, padx=5)
        sp_entry = tk.Entry(form_frame)
        sp_entry.grid(row=0, column=5, padx=5)

       
        def clear_entries():
            fn_entry.delete(0, tk.END)
            sn_entry.delete(0, tk.END)
            sp_entry.delete(0, tk.END)

 
        def on_select(event):
            selected = tree.selection()
            if selected:
                values = tree.item(selected[0])['values']
                clear_entries()
                fn_entry.insert(0, values[0])
                sn_entry.insert(0, values[1])
                sp_entry.insert(0, values[2])
        
        tree.bind("<<TreeviewSelect>>", on_select)

        def add_doctor():
            fn, sn, sp = fn_entry.get(), sn_entry.get(), sp_entry.get()
            if fn and sn and sp:
               
                for d in self.doctors:
                    if d.get_first_name() == fn and d.get_surname() == sn:
                        messagebox.showerror("Error", "Doctor already exists.")
                        return
                
                new_doc = Doctor(fn, sn, sp)
                self.doctors.append(new_doc)
                self.admin.save_doctors(self.doctors)
                refresh_list()
                clear_entries()
                messagebox.showinfo("Success", "Doctor Registered.")
            else:
                messagebox.showwarning("Input Error", "All fields are required.")

        def update_doctor():
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Select", "Please select a doctor to update.")
                return
            
        
            idx = tree.index(selected[0]) 
            doctor = self.doctors[idx]
            
            fn, sn, sp = fn_entry.get(), sn_entry.get(), sp_entry.get()
            
            if fn and sn and sp:
                doctor.set_first_name(fn)
                doctor.set_surname(sn)
                doctor.set_speciality(sp)
                self.admin.save_doctors(self.doctors)
                refresh_list()
                clear_entries()
                messagebox.showinfo("Success", "Doctor Updated.")
            else:
                messagebox.showwarning("Input Error", "All fields are required.")

        def delete_doctor():
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Select", "Please select a doctor to delete.")
                return
            
            idx = tree.index(selected[0])
            confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this doctor?")
            if confirm:
                self.doctors.pop(idx)
                self.admin.save_doctors(self.doctors)
                refresh_list()
                clear_entries()
                messagebox.showinfo("Deleted", "Doctor removed successfully.")

       
        btn_frame = tk.Frame(form_frame, bg="#eee")
        btn_frame.grid(row=1, column=0, columnspan=6, pady=10)

        tk.Button(btn_frame, text="Register New Doctor", bg="#4CAF50", fg="white", command=add_doctor).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Update Selected", bg="#2196F3", fg="white", command=update_doctor).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete Selected", bg="#f44336", fg="white", command=delete_doctor).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Clear Fields", command=clear_entries).pack(side=tk.LEFT, padx=5)

    
    def create_treeview(self, columns):
        self.clear_content()
        tree = ttk.Treeview(self.content_frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(self.content_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        return tree

    def view_patients(self):
        cols = ("Name", "Surname", "Age", "Mobile", "Doctor", "Symptoms")
        tree = self.create_treeview(cols)
        for p in self.patients:
            syms = ", ".join(p.get_symptoms())
            tree.insert("", tk.END, values=(p.first_name, p.surname, p.age, p.mobile, p.get_doctor(), syms))

    def view_discharged(self):
        cols = ("Name", "Surname", "Age", "Previous Doctor")
        tree = self.create_treeview(cols)
        for p in self.discharged_patients:
            tree.insert("", tk.END, values=(p.first_name, p.surname, p.age, p.get_doctor()))

   
    def register_patient_ui(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Register New Patient", font=("Arial", 16)).pack(pady=10)
        
        form_frame = tk.Frame(self.content_frame)
        form_frame.pack()

        entries = {}
        fields = ["First Name", "Surname", "Age", "Mobile", "Postcode"]
        
        for i, field in enumerate(fields):
            tk.Label(form_frame, text=field).grid(row=i, column=0, padx=5, pady=5, sticky="e")
            ent = tk.Entry(form_frame)
            ent.grid(row=i, column=1, padx=5, pady=5)
            entries[field] = ent

        def submit():
            try:
                age = int(entries["Age"].get())
                new_p = Patient(entries["First Name"].get(), entries["Surname"].get(), 
                                age, entries["Mobile"].get(), entries["Postcode"].get())
                self.patients.append(new_p)
                self.admin.save_patients(self.patients)
                messagebox.showinfo("Success", "Patient Registered Successfully")
                self.view_patients()
            except ValueError:
                messagebox.showerror("Error", "Age must be a number")

        tk.Button(form_frame, text="Register", command=submit, bg="#4CAF50", fg="white").grid(row=len(fields), columnspan=2, pady=20)

    
    def assign_doctor_ui(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Select a Patient and a Doctor", font=("Arial", 14)).pack()

        split_frame = tk.Frame(self.content_frame)
        split_frame.pack(fill=tk.BOTH, expand=True)

       
        p_frame = tk.Frame(split_frame)
        p_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tk.Label(p_frame, text="Patients").pack()
        p_tree = ttk.Treeview(p_frame, columns=("Name", "Current Doc"), show="headings")
        p_tree.heading("Name", text="Name")
        p_tree.heading("Current Doc", text="Current Doctor")
        p_tree.pack(fill=tk.BOTH, expand=True)
        
        for i, p in enumerate(self.patients):
            p_tree.insert("", tk.END, iid=i, values=(p.full_name(), p.get_doctor()))

       
        d_frame = tk.Frame(split_frame)
        d_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        tk.Label(d_frame, text="Doctors").pack()
        d_tree = ttk.Treeview(d_frame, columns=("Name", "Speciality"), show="headings")
        d_tree.heading("Name", text="Name")
        d_tree.heading("Speciality", text="Speciality")
        d_tree.pack(fill=tk.BOTH, expand=True)

        for i, d in enumerate(self.doctors):
            d_tree.insert("", tk.END, iid=i, values=(d.full_name(), d.get_speciality()))

        def assign():
            p_sel = p_tree.selection()
            d_sel = d_tree.selection()

            if not p_sel or not d_sel:
                messagebox.showwarning("Selection Missing", "Please select both a patient and a doctor.")
                return

            patient = self.patients[int(p_sel[0])]
            doctor = self.doctors[int(d_sel[0])]

            patient.link(doctor.full_name())
            doctor.add_patient(patient)
            
            self.admin.save_patients(self.patients)
            messagebox.showinfo("Success", f"Assigned {doctor.full_name()} to {patient.full_name()}")
            self.view_patients()

        tk.Button(self.content_frame, text="Assign Doctor", command=assign, bg="#2196F3", fg="white").pack(pady=10)

    
    def discharge_patient_ui(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Select Patient to Discharge", font=("Arial", 14)).pack()

        tree = ttk.Treeview(self.content_frame, columns=("Name", "Doctor"), show="headings")
        tree.heading("Name", text="Name")
        tree.heading("Doctor", text="Doctor")
        tree.pack(fill=tk.BOTH, expand=True)

        for i, p in enumerate(self.patients):
            tree.insert("", tk.END, iid=i, values=(p.full_name(), p.get_doctor()))

        def discharge():
            sel = tree.selection()
            if not sel: return
            
            idx = int(sel[0])
            patient = self.patients.pop(idx)
            self.discharged_patients.append(patient)
            
            self.admin.save_patients(self.patients)
            self.admin.save_discharged(self.discharged_patients)
            
            messagebox.showinfo("Discharged", f"{patient.full_name()} has been discharged.")
            self.view_discharged()

        tk.Button(self.content_frame, text="Discharge Selected", command=discharge, bg="#f44336", fg="white").pack(pady=10)

    
    def add_symptoms_ui(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Select Patient to Add Symptoms", font=("Arial", 14)).pack()

        tree = ttk.Treeview(self.content_frame, columns=("Name", "Symptoms"), show="headings")
        tree.heading("Name", text="Name")
        tree.heading("Symptoms", text="Symptoms")
        tree.pack(fill=tk.BOTH, expand=True)

        for i, p in enumerate(self.patients):
            tree.insert("", tk.END, iid=i, values=(p.full_name(), ", ".join(p.get_symptoms())))

        input_frame = tk.Frame(self.content_frame)
        input_frame.pack(pady=10)
        tk.Label(input_frame, text="New Symptom:").pack(side=tk.LEFT)
        sym_entry = tk.Entry(input_frame, width=30)
        sym_entry.pack(side=tk.LEFT, padx=5)

        def add_sym():
            sel = tree.selection()
            symptom = sym_entry.get()
            if not sel or not symptom: return

            patient = self.patients[int(sel[0])]
            patient.add_symptom(symptom)
            self.admin.save_patients(self.patients)
            
            messagebox.showinfo("Saved", "Symptom added.")
            self.add_symptoms_ui() # Refresh

        tk.Button(input_frame, text="Add", command=add_sym).pack(side=tk.LEFT)

    
    def relocate_patient_ui(self):
        self.assign_doctor_ui() 

  
    def management_report(self):
        total_docs = len(self.doctors)
        total_pats = len(self.patients)
        
        doc_counts = {}
        for p in self.patients:
            d_name = p.get_doctor()
            doc_counts[d_name] = doc_counts.get(d_name, 0) + 1
        
        doc_report = "\n".join([f"{k}: {v}" for k,v in doc_counts.items()])

        illness_counts = {}
        for p in self.patients:
            for s in p.get_symptoms():
                illness_counts[s] = illness_counts.get(s, 0) + 1
        
        ill_report = "\n".join([f"{k}: {v}" for k,v in illness_counts.items()])

        report_text = (f"--- HOSPITAL REPORT ---\n\n"
                       f"Total Doctors: {total_docs}\n"
                       f"Total Patients: {total_pats}\n\n"
                       f"--- Patients per Doctor ---\n{doc_report}\n\n"
                       f"--- Illness Frequency ---\n{ill_report}")
        
        self.show_text_window("Management Report", report_text)

    def family_report_ui(self):
        families = {}
        for p in self.patients:
            families.setdefault(p.surname, []).append(p.first_name)
        
        text = ""
        for surname, members in families.items():
            text += f"Family: {surname}\n"
            for m in members:
                text += f"  - {m}\n"
            text += "\n"
            
        self.show_text_window("Family Report", text)

    def show_text_window(self, title, content):
        win = tk.Toplevel(self.root)
        win.title(title)
        txt = tk.Text(win, width=50, height=20)
        txt.pack(fill=tk.BOTH, expand=True)
        txt.insert(tk.END, content)

    
    def update_admin_ui(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Update Admin Details", font=("Arial", 14)).pack(pady=10)
        
        form = tk.Frame(self.content_frame)
        form.pack()
        
        tk.Label(form, text="New Username:").grid(row=0, column=0)
        u_ent = tk.Entry(form)
        u_ent.grid(row=0, column=1)
        
        tk.Label(form, text="New Password:").grid(row=1, column=0)
        p_ent = tk.Entry(form)
        p_ent.grid(row=1, column=1)

        def save_admin():
            new_u = u_ent.get()
            new_p = p_ent.get()
            if new_u and new_p:
               
                self.admin._Admin__username = new_u
                self.admin._Admin__password = new_p
                messagebox.showinfo("Success", "Admin details updated.")
            else:
                messagebox.showerror("Error", "Fields cannot be empty")

        tk.Button(form, text="Update", command=save_admin).grid(row=2, columnspan=2, pady=10)

    def save_and_exit(self):
        """Saves all current data to text files and closes the application."""
        try:
            
            self.admin.save_patients(self.patients)
            self.admin.save_doctors(self.doctors)
            self.admin.save_discharged(self.discharged_patients)
            messagebox.showinfo("Data Saved", "All records have been successfully saved to:\n- doctors.txt\n- patients.txt\n- discharged_patients.txt\n\nThe application will now close.")
            self.root.destroy() 
        except Exception as e:
            messagebox.showerror("Save Error", f"An error occurred while saving: {e}")