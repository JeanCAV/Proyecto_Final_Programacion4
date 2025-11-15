from model.doctor import Doctor

class Hospital:
    def __init__(self, name, hospital_id, doctors=None):
        self.name = name
        self.hospital_id = hospital_id
        self.doctors = doctors if doctors is not None else [] 

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Debe ingresar un nombre de hospital válido.")
        self._name = value.strip()

    @property
    def hospital_id(self):
        return self._hospital_id

    @hospital_id.setter
    def hospital_id(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("El ID del hospital debe ser un número positivo.")
        self._hospital_id = value


    def get_doctors(self):
        return self.doctors
    
    def add_doctor(self, doctor_object):
        self.doctors.append(doctor_object)

    def to_dict(self):
        return {
            "name": self.name,
            "hospital_id": self.hospital_id,
            "doctors": [doctor.to_dict() for doctor in self.doctors] 
        }

    @staticmethod
    def from_dict(data):
        doctors_list = []
        for doc_data in data.get("doctors", []):
            doctors_list.append(Doctor.from_dict(doc_data))
            
        return Hospital(
            name=data["name"],
            hospital_id=data["hospital_id"],
            doctors=doctors_list
        )