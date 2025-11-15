import json
from model.hospital import Hospital

FILE_PATH = "data/hospitales.json" 

def save_hospitals(hospitals_list):
    data_to_save = [hospital.to_dict() for hospital in hospitals_list]
    
    try:
        with open(FILE_PATH, 'w') as file:
            json.dump(data_to_save, file, indent=4)
            
    except IOError as e:
        print(f"Error guardando en JSON: {e}")



def load_hospitals():
    try:
        with open(FILE_PATH, 'r') as file:
            data_list = json.load(file)

            hospitals_list = [Hospital.from_dict(data) for data in data_list]
            return hospitals_list
            
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
    except IOError as e:
        print(f"Error cargando desde JSON: {e}")
        return []