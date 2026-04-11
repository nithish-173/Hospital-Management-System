from hospital import Hospital

h = Hospital()

# Add Departments
h.add_department("Cardiology")
h.add_department("Neurology")

# Add Doctors
h.add_doctor(1, "Arun", "Cardiology")
h.add_doctor(2, "Meena", "Neurology")

# Add Patients
h.add_patient(101, "Ravi", 30, "Male")
h.add_patient(102, "Priya", 25, "Female")

# Book Appointment
h.book_appointment(1, 101, 1, "2026-04-10")

# Display Data
print("\nPatients:")
h.show_patients()

print("\nDoctors:")
h.show_doctors()

print("\nAppointments:")
h.show_appointments()