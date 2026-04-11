class Appointment:
    def __init__(self, appointment_id, patient, doctor, date, time="", app_type="Consultation", status="scheduled"):
        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time
        self.app_type = app_type
        self.status = status

    def to_dict(self):
        return {
            'patient_id': self.patient.patient_id,
            'doctor_id': self.doctor.doctor_id,
            'date': self.date,
            'time': self.time,
            'app_type': self.app_type,
            'status': self.status
        }

    def __str__(self):
        return f"{self.appointment_id}: {self.patient.name} -> {self.doctor.name} on {self.date} at {self.time} ({self.status})"