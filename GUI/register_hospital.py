from PySide6.QtWidgets import (
    QDialog, QLineEdit, QVBoxLayout, QFormLayout, 
    QDialogButtonBox, QMessageBox, QGroupBox, QLabel
)

class RegisterHospitalDialog(QDialog):
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Registrar Hospital y Doctor")

        self.main_layout = QVBoxLayout(self)
        # --- Sección del Hospital ---
        hospital_group = QGroupBox("Datos del Hospital")
        form_layout_hospital = QFormLayout()
        
        self.hospital_name_input = QLineEdit()
        form_layout_hospital.addRow("Nombre del Hospital:", self.hospital_name_input)
        
        hospital_group.setLayout(form_layout_hospital)
        self.main_layout.addWidget(hospital_group)

        # --- Sección del Doctor ---
        doctor_group = QGroupBox("Datos del Doctor")
        form_layout_doctor = QFormLayout()
        
        self.doctor_name_input = QLineEdit()
        self.doctor_specialty_input = QLineEdit()
        self.doctor_dni_input = QLineEdit()
        
        form_layout_doctor.addRow("Nombre del Doctor:", self.doctor_name_input)
        form_layout_doctor.addRow("Especialidad:", self.doctor_specialty_input)
        form_layout_doctor.addRow("Cédula (DNI):", self.doctor_dni_input)
        
        doctor_group.setLayout(form_layout_doctor)
        self.main_layout.addWidget(doctor_group)

        # --- Botones OK y Cancelar ---
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject) 
        
        self.main_layout.addWidget(button_box)

    def accept(self):
        # Validar que ningun campo este vacio
        if (not self.hospital_name_input.text() or
            not self.doctor_name_input.text() or
            not self.doctor_specialty_input.text() or
            not self.doctor_dni_input.text()):

            QMessageBox.warning(self, "Datos incompletos", "Por favor, llene todos los campos.")
        else:
            super().accept() 

    def get_data(self):
        hospital_name = self.hospital_name_input.text()

        doctors_data = [
            {
                'name': self.doctor_name_input.text(),
                'specialty': self.doctor_specialty_input.text(),
                'dni': self.doctor_dni_input.text()
            }
        ]
        
        return hospital_name, doctors_data