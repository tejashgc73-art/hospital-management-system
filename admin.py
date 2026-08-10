from doctor import Doctor
class Admin:
    """A class that deals with the Admin operations"""

    def __init__(self, username, password, address=''):
        self.__username = username
        self.__password = password
        self.__address = address

    def view(self, a_list):
        for index, item in enumerate(a_list):
            print(f'{index + 1:3}|{item}')

    def login(self):
        print("-----Login-----")
        username = input('Enter the username: ')
        password = input('Enter the password: ')

        if username == self.__username and password == self.__password:
            print(f'Welcome {username}')
            return username
        else:
            raise Exception("Username or password did not match!")

    def find_index(self, index, doctors):
        return index in range(len(doctors))

    def get_doctor_details(self):
        first_name = input("Enter doctor's first name: ")
        surname = input("Enter doctor's surname: ")
        speciality = input("Enter doctor's speciality: ")
        return first_name, surname, speciality

    def save_doctors(self, doctors):
        with open("doctors.txt", "w") as file:
            for doc in doctors:
                file.write(doc.to_file_string() + "\n")

    def save_patients(self, patients):
        with open("patients.txt", "w") as file:
            for pt in patients:
                file.write(pt.to_file_string() + "\n")

    def save_discharged(self, discharged_patients):
        with open("discharged_patients.txt", "w") as file:
            for p in discharged_patients:
                file.write(p.to_file_string() + "\n")

    def doctor_management(self, doctors):
        print("-----Doctor Management-----")
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        op = input("Input: ")

        if op == '1':
            print("-----Register-----")
            first_name, surname, speciality = self.get_doctor_details()

            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                    print("Name already exists.")
                    return

            doctors.append(Doctor(first_name, surname, speciality))
            self.save_doctors(doctors)
            print("Doctor registered.")

        elif op == '2':
            print("-----List of Doctors-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

        elif op == '3':
            print("-----Update Doctor's Details-----")
            self.view(doctors)

            try:
                index = int(input('Enter the ID of the doctor: ')) - 1
                doctor = doctors[index]
            except (ValueError, IndexError):
                print("Doctor not found.")
                return

            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Speciality')

            field = input("Input: ")

            if field == '1':
                doctor.set_first_name(input("Enter new first name: "))
            elif field == '2':
                doctor.set_surname(input("Enter new surname: "))
            elif field == '3':
                doctor.set_speciality(input("Enter new speciality: "))
            else:
                print("Invalid option")

            self.save_doctors(doctors)
            print("doctors updated")

        elif op == '4':
            print("-----Delete Doctor-----")
            self.view(doctors)

            try:
                index = int(input('Enter the ID of the doctor to be deleted: ')) - 1
                doctors.pop(index)
                self.save_doctors(doctors)
                print("Doctor deleted.")
            except (ValueError, IndexError):
                print("Invalid ID.")

        else:
            print("Invalid operation chosen.")

    def view_patient(self, patients):
        print("-----View Patients-----")
        print("ID | Full Name | Doctor | Age | Mobile | Postcode | Symptoms")
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):
        print("-----Assign Doctor-----")
        self.view(patients)

        try:
            patient_index = int(input('Enter patient ID: ')) - 1
            patient = patients[patient_index]
        except (ValueError, IndexError):
            print("Invalid patient ID.")
            return

        self.view(doctors)

        try:
            doctor_index = int(input('Enter doctor ID: ')) - 1
            doctor = doctors[doctor_index]
        except (ValueError, IndexError):
            print("Invalid doctor ID.")
            return

        patient.link(doctor.full_name())
        doctor.add_patient(patient)
        print("Doctor assigned successfully.")

    def discharge(self, patients, discharged_patients):
        print("-----Discharge Patient-----")

        while True:
            choice = input("Discharge a patient? (Y/N): ").upper()
            if choice == 'N':
                break
            elif choice == 'Y':
                self.view(patients)
                try:
                    index = int(input("Enter patient ID: ")) - 1
                    discharged_patients.append(patients.pop(index))
                    self.save_patients(patients)
                    self.save_discharged(discharged_patients)
                    print("Patient discharged.")
                except (ValueError, IndexError):
                    print("Invalid ID.")
            else:
                print("Enter Y or N.")

    def view_discharge(self, discharged_patients):
        print("-----Discharged Patients-----")
        self.view(discharged_patients)

    def update_details(self):
        print('1 Username\n2 Password\n3 Address')
        op = input('Input: ')

        if op == '1':
            self.__username = input("New username: ")
        elif op == '2':
            pw = input("New password: ")
            if pw == input("Confirm password: "):
                self.__password = pw
        elif op == '3':
            self.__address = input("New address: ")
        else:
            print("Invalid option.")
    
    def add_symptoms_to_patient(self, patients):
        print("ID | Full Name | Doctor | Age | Mobile | Postcode | Symptoms")
        self.view(patients)
        try:
            idx = int(input("Patient ID: ")) - 1
            if not self.find_index(idx, patients):
                print("Patient not found.")
                return
        except ValueError:
            print("Invalid ID.")
            return

        while True:
            s = input("Enter symptom (Enter to stop): ")
            if s == "":
                break
            patients[idx].add_symptom(s)

        self.save_patients(patients)
        print("Symptoms saved.")
    
    # ---------------- REPORT ----------------
    def management_report(self, doctors, patients):
        print("\n--- Management Report ---")
        print("Total doctors:", len(doctors))

        print("\nPatients per doctor:")
        for d in doctors:
            count = sum(1 for p in patients if p.get_doctor() == d.full_name())
            print(f"{d.full_name()}: {count}")

        illness = {}
        for p in patients:
            for s in p.get_symptoms():
                illness[s] = illness.get(s, 0) + 1

        print("\nPatients by illness:")
        for k, v in illness.items():
            print(f"{k}: {v}")
    
    def group_by_family(self, patients):
        families = {}
        for p in patients:
            families.setdefault(p.surname, []).append(p)

        for fam, members in families.items():
            print(f"\nFamily: {fam}")
            for m in members:
                print(" ", m.full_name())
    
    def relocate_patient(self, patients, doctors):
        self.view(patients)
        try:
            p_idx = int(input("Patient ID: ")) - 1
            patient = patients[p_idx]
        except (ValueError, IndexError):
            print("Invalid ID")
            return

        for d in doctors:
            d.remove_patient(patient)
        self.view(doctors)

        try:
            new_idx = int(input("New Doctor ID: ")) - 1
            new_doc = doctors[new_idx]
        except (ValueError, IndexError):
            print("Invalid ID")
            return

        patient.link(new_doc.full_name())
        new_doc.add_patient(patient)
        print("relocate patient succcessfully")
        self.save_patients(patients)