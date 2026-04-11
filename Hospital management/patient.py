class Patient:
    def __init__(self, patient_id, name, age, gender, blood_group="", contact="", email="", address="", assigned_doctor="", status="Outpatient"):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.blood_group = blood_group
        self.contact = contact
        self.email = email
        self.address = address
        self.assigned_doctor = assigned_doctor
        self.status = status

    def to_dict(self):
        return {
            'patient_id': self.patient_id,
            'name': self.name,
            'age': self.age,
            'gender': self.gender,
            'blood_group': self.blood_group,
            'contact': self.contact,
            'email': self.email,
            'address': self.address,
            'assigned_doctor': self.assigned_doctor,
            'status': self.status
        }

    def __str__(self):
        return f"{self.patient_id} - {self.name} ({self.age}, {self.gender})"