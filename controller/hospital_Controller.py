from persistence.storage_hospital import load_hospitals, save_hospitals

from model.hospital import Hospital
from model.doctor import Doctor

class HospitalController:
    
    def __init__(self):
        """
        Al iniciar el controlador, se cargan los datos del .JSON.
        """
        self.hospitals = load_hospitals() 


# controller/hospital_controller.py

    def add_hospital_and_doctors(self, hospital_name, doctors_data):
        """
        Crea un nuevo hospital y le asigna una lista de doctores.
        Guarda todo en JSON.
        """
        if self.hospitals:
            new_id = max(h.hospital_id for h in self.hospitals) + 1
        else:
            new_id = 1

        #Crear los objetos Doctor
        new_doctor_objects = []
        for doc_data in doctors_data:
            doctor = Doctor(
                doctor_name=doc_data['name'], 
                specialty=doc_data['specialty'], 
                dni=doc_data['dni']
            )
            new_doctor_objects.append(doctor)

        #Crear el objeto Hospital
        new_hospital = Hospital(
            name=hospital_name,         
            hospital_id=new_id,         
            doctors=new_doctor_objects 
        )

        #Guardar en persistence
        self.hospitals.append(new_hospital)
        save_hospitals(self.hospitals)
        
        return new_hospital


    # -----------------------------------------------------------------
    # search_by_dni() 
    # -----------------------------------------------------------------
  
    def search_by_dni(self, dni_to_find):
        try:
            dni_int = int(dni_to_find)
        except ValueError:
            raise ValueError("El DNI ingresado no es un número.")
        
        for hospital in self.hospitals:
            for doctor in hospital.get_doctors(): 
                if doctor.get_dni() == dni_int:
                    return doctor, hospital 
        
        return None, None
    
    #buscar hospital por id
    def find_hospital_by_id(self, hospital_id):
            for hosp in self.hospitals:
                if hosp.hospital_id == hospital_id:
                    return hosp
            return None


    #retornar lista de hospitales
    def get_hospitals_summary(self):
        return [(h.hospital_id, h.name) for h in self.hospitals]

    #añadir doctor a hospital existente
    def add_doctor_to_hospital(self, hospital_id, doctor_data):
        hospital = self.find_hospital_by_id(hospital_id)
        if hospital is None:
            raise ValueError(f"No se encontró el hospital con ID {hospital_id}")

        new_doctor = Doctor(
            doctor_name=doctor_data['name'],
            specialty=doctor_data['specialty'],
            dni=doctor_data['dni']
        )
        hospital.add_doctor(new_doctor)
        save_hospitals(self.hospitals) 
        return new_doctor