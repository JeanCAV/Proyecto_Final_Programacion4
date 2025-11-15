class Doctor:
    def __init__(self, doctor_name, specialty, dni):
        try:
            dni_int = int(dni)
        except ValueError:
            raise ValueError("El DNI debe ser un valor numérico.")
        if dni_int <= 0:
            raise ValueError("El DNI debe ser un número positivo.")
        self.dni = dni_int 
        self.doctor_name = doctor_name
        self.specialty = specialty

    @property
    def doctor_name(self):
        return self._doctor_name

    @doctor_name.setter
    def doctor_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Debe ingresar un nombre de doctor válido.")
        self._doctor_name = value.strip()

    @property
    def specialty(self):
        return self._specialty

    @specialty.setter
    def specialty(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Debe ingresar una especialidad válida.")
        self._specialty = value.strip()

    @property
    def dni(self):
        return self._dni

    @dni.setter
    def dni(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("El DNI debe ser un número positivo.")
        self._dni = value


    def get_dni(self):
        return self.dni
    
    def to_dict(self):
        """Convierte el objeto Doctor a un diccionario."""
        return {
            "doctor_name": self.doctor_name,
            "specialty": self.specialty,
            "dni": self.dni
        }

    @staticmethod
    def from_dict(data):
        return Doctor(
            data["doctor_name"],
            data["specialty"],
            data["dni"]
        )