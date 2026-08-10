class Doctor:
    def __init__(self, first_name, surname, speciality):
        self.__first_name = first_name
        self.__surname = surname
        self.__speciality = speciality
        self.patients = []

    def full_name(self):
        return f"{self.__first_name} {self.__surname}"

    def get_first_name(self):
        return self.__first_name

    def get_surname(self):
        return self.__surname

    def get_speciality(self):
        return self.__speciality

    def set_first_name(self, name):
        self.__first_name = name

    def set_surname(self, name):
        self.__surname = name

    def set_speciality(self, spec):
        self.__speciality = spec

    def add_patient(self, patient):
        if patient not in self.patients:
            self.patients.append(patient)

    def remove_patient(self, patient):
        if patient in self.patients:
            self.patients.remove(patient)

    def to_file_string(self):
        return f"{self.__first_name}|{self.__surname}|{self.__speciality}"

    def __str__(self):
        return f"{self.full_name():^30}|{self.__speciality:^15}"