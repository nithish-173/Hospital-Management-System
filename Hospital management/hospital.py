import json
import os
from patient import Patient
from doctor import Doctor
from department import Department
from appointment import Appointment

DATA_FILE = "database/data.json"

class Hospital:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.departments = {}
        self.appointments = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = {}
                # Load patients
                for pid, p in data.get('patients', {}).items():
                    self.patients[int(pid)] = Patient(int(pid), p.get('name'), p.get('age'), p.get('gender'), p.get('blood_group',''), p.get('contact',''), p.get('email',''), p.get('address',''), p.get('assigned_doctor',''), p.get('status','Outpatient'))
                # Load doctors
                for did, d in data.get('doctors', {}).items():
                    self.doctors[int(did)] = Doctor(int(did), d.get('name'), d.get('dept_name'), d.get('specialization',''), d.get('experience',0), d.get('qualification',''), d.get('contact',''), d.get('email',''))
                # Load departments
                for dname, dept_data in data.get('departments', {}).items():
                    dept = Department(dname, dept_data.get('head',''), dept_data.get('total_beds',0), dept_data.get('contact',''))
                    for did in dept_data.get('doctors', []):
                        if int(did) in self.doctors:
                            dept.add_doctor(self.doctors[int(did)])
                    self.departments[dname] = dept
                # Load appointments
                for aid, a in data.get('appointments', {}).items():
                    pid = a.get('patient_id')
                    did = a.get('doctor_id')
                    if pid in self.patients and did in self.doctors:
                        app = Appointment(int(aid), self.patients[pid], self.doctors[did], a.get('date'), a.get('time',''), a.get('app_type','Consultation'), a.get('status','scheduled'))
                        self.appointments[int(aid)] = app

    def save_data(self):
        os.makedirs("database", exist_ok=True)
        data = {
            'patients': {str(pid): p.to_dict() for pid, p in self.patients.items()},
            'doctors': {str(did): d.to_dict() for did, d in self.doctors.items()},
            'departments': {dname: dept.to_dict() for dname, dept in self.departments.items()},
            'appointments': {str(aid): a.to_dict() for aid, a in self.appointments.items()}
        }
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=4)

    # Add Department
    def add_department(self, name, head="", total_beds=0, contact=""):
        if name not in self.departments:
            self.departments[name] = Department(name, head, total_beds, contact)
            self.save_data()

    # Add Doctor
    def add_doctor(self, name, dept_name, specialization="", experience=0, qualification="", contact="", email=""):
        doctor_id = 1 if not self.doctors else max(self.doctors.keys()) + 1
        doctor = Doctor(doctor_id, name, dept_name, specialization, experience, qualification, contact, email)
        self.doctors[doctor_id] = doctor
        if dept_name in self.departments:
            self.departments[dept_name].add_doctor(doctor)
        self.save_data()

    # Add Patient
    def add_patient(self, name, age, gender, blood_group="", contact="", email="", address="", assigned_doctor="", status="Outpatient"):
        patient_id = 1 if not self.patients else max(self.patients.keys()) + 1
        self.patients[patient_id] = Patient(patient_id, name, age, gender, blood_group, contact, email, address, assigned_doctor, status)
        self.save_data()

    # Book Appointment
    def book_appointment(self, patient_id, doctor_id, date, time="", app_type="Consultation", status="scheduled"):
        if patient_id in self.patients and doctor_id in self.doctors:
            app_id = 1 if not self.appointments else max(self.appointments.keys()) + 1
            patient = self.patients[patient_id]
            doctor = self.doctors[doctor_id]
            appointment = Appointment(app_id, patient, doctor, date, time, app_type, status)
            self.appointments[app_id] = appointment
            self.save_data()
            return True
        return False

    def complete_appointment(self, app_id):
        if app_id in self.appointments:
            self.appointments[app_id].status = "completed"
            self.save_data()
            return True
        return False

    def remove_appointment(self, app_id):
        if app_id in self.appointments:
            self.appointments[app_id].status = "cancelled"
            self.save_data()
            return True
        return False

    # View Data
    def show_patients(self):
        for p in self.patients.values():
            print(p)

    def show_doctors(self):
        for d in self.doctors.values():
            print(d)

    def show_appointments(self):
        for a in self.appointments.values():
            print(a)