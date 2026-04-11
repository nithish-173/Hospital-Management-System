class Department:
    def __init__(self, name, head="", total_beds=0, contact=""):
        self.name = name
        self.head = head
        self.total_beds = total_beds
        self.contact = contact
        self.doctors = []

    def add_doctor(self, doctor):
        if doctor.doctor_id not in [d.doctor_id for d in self.doctors]:
            self.doctors.append(doctor)

    def to_dict(self):
        return {
            'name': self.name,
            'head': self.head,
            'total_beds': self.total_beds,
            'contact': self.contact,
            'doctors': [d.doctor_id for d in self.doctors]
        }

    def __str__(self):
        return f"Department: {self.name} (Doctors: {len(self.doctors)})"