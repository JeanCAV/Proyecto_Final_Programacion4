from PySide6.QtWidgets import (
    QDialog, QLineEdit, QVBoxLayout, QFormLayout, 
    QDialogButtonBox, QMessageBox, QGroupBox, QLabel, QComboBox
)

class AddDoctorDialog(QDialog):
    
    def __init__(self, hospitals_list, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Añadir Doctor a Hospital")

        self.hospitals_list = hospitals_list
        self.main_layout = QVBoxLayout(self)

        hospital_group = QGroupBox("Seleccionar Hospital")
        form_layout_hospital = QFormLayout()
        
        self.hospital_combo = QComboBox()
        for hospital_id, hospital_name in self.hospitals_list:
            self.hospital_combo.addItem(hospital_name, userData=hospital_id)
            
        form_layout_hospital.addRow("Hospital:", self.hospital_combo)
        
        hospital_group.setLayout(form_layout_hospital)
        self.main_layout.addWidget(hospital_group)

        doctor_group = QGroupBox("Datos del Nuevo Doctor")
        form_layout_doctor = QFormLayout()
        
        self.doctor_name_input = QLineEdit()
        self.doctor_specialty_input = QLineEdit()
        self.doctor_dni_input = QLineEdit()
        
        form_layout_doctor.addRow("Nombre del Doctor:", self.doctor_name_input)
        form_layout_doctor.addRow("Especialidad:", self.doctor_specialty_input)
        form_layout_doctor.addRow("Cédula (DNI):", self.doctor_dni_input)
        
        doctor_group.setLayout(form_layout_doctor)
        self.main_layout.addWidget(doctor_group)

        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        self.main_layout.addWidget(button_box)

    def accept(self):
        #Validaciones
        if (not self.doctor_name_input.text() or
            not self.doctor_specialty_input.text() or
            not self.doctor_dni_input.text()):
            QMessageBox.warning(self, "Datos incompletos", "Por favor, llene todos los campos del doctor.")
            return

        dni_texto = self.doctor_dni_input.text()
        try:
            dni_int = int(dni_texto)
            if dni_int <= 0:
                raise ValueError()
        except ValueError:
            QMessageBox.warning(self, "DNI Inválido", "El DNI debe ser un número positivo.")
            return

        if self.hospital_combo.currentIndex() == -1:
             QMessageBox.warning(self, "Sin Hospital", "No hay hospitales para seleccionar.")
             return

        super().accept() 

    def get_data(self):

        selected_hospital_id = self.hospital_combo.currentData()
        
        doctor_data = {
            'name': self.doctor_name_input.text(),
            'specialty': self.doctor_specialty_input.text(),
            'dni': self.doctor_dni_input.text() 
        }
        
        return selected_hospital_id, doctor_data