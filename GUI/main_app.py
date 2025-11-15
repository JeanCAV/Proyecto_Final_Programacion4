import sys
from PySide6.QtWidgets import (QMainWindow, QMessageBox, QDialog, QInputDialog, 
                               QTableWidget, QTableWidgetItem, QVBoxLayout)
from PySide6.QtCore import Qt
from .ui_mainwindow import Ui_mainWindow 
from controller.hospital_Controller import HospitalController
from .register_hospital import RegisterHospitalDialog
from .add_doctor import AddDoctorDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_mainWindow()
        self.ui.setupUi(self)
        self.controller = HospitalController()

        # CONECTAR BOTONES
        
        # btnSearchHopital' (Registrar) -> 'self.open_register_dialog'
        self.ui.btnSearchHopital.clicked.connect(self.open_register_dialog)
        
        #'btnsearchDNI' (Buscar por DNI) -> 'self.open_search_dialog'
        self.ui.btnsearchDNI.clicked.connect(self.open_search_dialog)

        #'btn_add_doctor' (Añadir Doctor) -> 'self.open_add_doctor_dialog'
        self.ui.btnadddoctor.clicked.connect(self.open_add_doctor_dialog)

    #MÉTODOS 
    
    #registrar hospital
    def open_register_dialog(self):
        dialog = RegisterHospitalDialog(self)

        if dialog.exec() == QDialog.Accepted:
            hospital_name, doctors_list = dialog.get_data()
            
            try:
                self.controller.add_hospital_and_doctors(hospital_name, doctors_list)
                QMessageBox.information(
                    self, "Exito", "Hospital registrado correctamente."
                )
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo registrar: {e}")

    #buscar doctor
    def open_search_dialog(self):
        dni_texto, ok = QInputDialog.getText(self, "Buscar Doctor", "Ingrese la Cédula (DNI):")

        if ok and dni_texto:
            try:
                doctor, hospital = self.controller.search_by_dni(dni_texto)
                
                if doctor and hospital:
                    self.show_search_results(doctor, hospital)
                else:
                    QMessageBox.warning(self, "No Encontrado", "No se encontró ningún doctor con esa Cédula.")
            
            except ValueError as ve:
                QMessageBox.critical(self, "Error de Búsqueda", f"{ve}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Error de búsqueda: {e}")

    #añadir doctor
    def open_add_doctor_dialog(self):
        try:
            hospitals_list = self.controller.get_hospitals_summary()

            if not hospitals_list:
                QMessageBox.warning(self, "Error", "No hay hospitales registrados.")
                return

            dialog = AddDoctorDialog(hospitals_list, self)

            if dialog.exec() == QDialog.Accepted:
                hospital_id, doctor_data = dialog.get_data()
                new_doctor = self.controller.add_doctor_to_hospital(hospital_id, doctor_data)
                QMessageBox.information(
                    self, 
                    "Éxito", 
                    f"Doctor '{new_doctor.doctor_name}' añadido correctamente."
                )
        
        except ValueError as ve: 
            QMessageBox.critical(self, "Error de Lógica", f"{ve}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Ocurrió un error inesperado: {e}")


    # Mostrar resultados de búsqueda
    def show_search_results(self, doctor, hospital):
        result_dialog = QDialog(self)
        result_dialog.setWindowTitle("Resultados de la Búsqueda")
        result_dialog.setMinimumSize(400, 150) # Tamaño
        
        #Crear la tabla
        table = QTableWidget()
        table.setRowCount(3) 
        table.setColumnCount(2) 
        table.setHorizontalHeaderLabels(["Dato", "Información"])

        table.setItem(0, 0, QTableWidgetItem("Doctor"))
        table.setItem(0, 1, QTableWidgetItem(doctor.doctor_name)) 

        table.setItem(1, 0, QTableWidgetItem("Especialidad"))
        table.setItem(1, 1, QTableWidgetItem(doctor.specialty))
        
        table.setItem(2, 0, QTableWidgetItem("Hospital"))
        table.setItem(2, 1, QTableWidgetItem(hospital.name)) 
        
        table.horizontalHeader().setStretchLastSection(True)

        layout = QVBoxLayout()
        layout.addWidget(table)
        result_dialog.setLayout(layout)
        result_dialog.exec()