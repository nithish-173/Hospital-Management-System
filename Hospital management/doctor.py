class Doctor:
    def __init__(self, doctor_id, name, dept_name, specialization="", experience=0, qualification="", contact="", email=""):
        self.doctor_id = doctor_id
        self.name = name
        self.dept_name = dept_name
        self.specialization = specialization
        self.experience = experience
        self.qualification = qualification
        self.contact = contact
        self.email = email

    def to_dict(self):
        return {
            'doctor_id': self.doctor_id,
            'name': self.name,
            'dept_name': self.dept_name,
            'specialization': self.specialization,
            'experience': self.experience,
            'qualification': self.qualification,
            'contact': self.contact,
            'email': self.email
        }

    def __str__(self):
        return f"{self.doctor_id}: Dr. {self.name} ({self.dept_name})"