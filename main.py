import shutil
shutil.rmtree("__pycache__", ignore_errors=True)
from admin import Admin
from doctor import Doctor
from patient import Patient
import tkinter as tk
from gui import HospitalGUI


def load_doctors():
    doctors = []
    try:
        with open("doctors.txt","r") as file:
            for line in file:
                fn, sn, sp = line.strip().split("|")
                doctors.append(Doctor(fn, sn, sp))
    except FileNotFoundError:
        pass
    return doctors


def load_patients():
    patients = []
    try:
        with open("patients.txt") as file:
            for line in file:
                fn, sn, ag, mo, pc, doc,sy = line.strip().split("|")
                p = Patient(fn, sn, int(ag), mo, pc,)
                p.link(doc)
                patients.append(p)
    except FileNotFoundError:
        pass
    return patients


def load_discharged():
    discharged = []
    try:
        with open("discharged_patients.txt","r") as file:
            for line in file:
                fn, sn, ag, mo, pc, doc,sy = line.strip().split("|")
                p = Patient(fn, sn, int(ag), mo, pc,)
                p.link(doc)
                discharged.append(p)
    except FileNotFoundError:
        pass
    return discharged


def main():
    root = tk.Tk()
    app = HospitalGUI(root)
    root.mainloop()
    admin = Admin('admin', '123', 'B1 1AB')
    doctors = load_doctors()
    patients = load_patients()
    discharged = load_discharged()

    while True:
        try:
            admin.login()
            break
        except Exception:
            print("Incorrect login.")

    running = True
    while running:
        print("""
1.Doctor management
2.View patients 
3.Register patient            
4.Discharge patient
5.View discharged
6.Assign doctor
7.Add symptoms
8.Relocate patient
9.Group by family    
10.Management  Report 
11.Update admin                                 
12. Quit
""")
        choice = input("Option: ")

        if choice == "1":
            admin.doctor_management(doctors)
        elif choice == "2":
            admin.view_patient(patients)
        elif choice == "3":
            fn = input("First name: ")
            sn = input("Surname: ")
            try:
              ag = int(input("Age: "))
            except ValueError:
                print("Enter a number")
                continue
            mo = input("Mobile: ")
            pc = input("Postcode: ")
            patients.append(Patient(fn, sn, ag, mo, pc))
            admin.save_patients(patients)
            print("patients added succesfully")
        elif choice=="4":
            admin.discharge(patients, discharged)   
        elif choice == "5":
            admin.view_discharge(discharged)
        elif choice == "6":
            admin.assign_doctor_to_patient(patients, doctors)
        elif choice == "7":
            admin.add_symptoms_to_patient(patients)    
        elif choice=="8":
            admin.relocate_patient(patients, doctors)
        elif choice=="9":
            admin.group_by_family(patients)
        elif choice=="10":
            admin.management_report(doctors, patients)
        elif choice=="11":
             admin.update_details()
        elif choice == "12":
            running = False
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()