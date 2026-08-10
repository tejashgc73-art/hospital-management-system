class Patient:
    def __init__(self, first_name, surname, age, mobile, postcode):
        self.first_name = first_name
        self.surname = surname
        self.age = age
        self.mobile = mobile
        self.postcode = postcode
        self.__doctor = 'None'
        self.__symptoms = []

    def full_name(self):
        return f'{self.first_name} {self.surname}'

    def get_doctor(self):
        return self.__doctor
    def get_symptoms(self):
        return self.__symptoms.copy()

    def link(self, doctor):
        self.__doctor = doctor

    def add_symptom(self, symptom):
        self.__symptoms.append(symptom)

    def print_symptoms(self):
        if not self.__symptoms:
            print("No symptoms recorded.")
        else:
            print("Symptoms:")
            for s in self.__symptoms:
                print(f"- {s}")

    def to_file_string(self):
        symptoms_str = ",".join(self.__symptoms)
        return f"{self.first_name}|{self.surname}|{self.age}|{self.mobile}|{self.postcode}|{self.__doctor}|{symptoms_str}"

    def __str__(self):
        symptoms = ", ".join(self.__symptoms) if self.__symptoms else "None"
        return (
            f'{self.full_name():^25}|'
            f'{self.__doctor:^25}|'
            f'{self.age:^5}|'
            f'{self.mobile:^15}|'
            f'{self.postcode:^10}|'
            f'{symptoms:^20}'
        )