from flask import Flask, render_template, request, redirect, url_for
from hospital import Hospital
import datetime

app = Flask(__name__)
hospital = Hospital()

@app.route('/')
def index():
    return render_template('index.html', 
                         patients=hospital.patients.values(),
                         doctors=hospital.doctors.values(),
                         departments=hospital.departments.values(),
                         appointments=hospital.appointments.values())

@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form.get('name')
    age = request.form.get('age')
    gender = request.form.get('gender')
    blood_group = request.form.get('blood_group', '')
    contact = request.form.get('contact', '')
    email = request.form.get('email', '')
    address = request.form.get('address', '')
    assigned_doctor = request.form.get('assigned_doctor', '')
    status = request.form.get('status', 'Outpatient')
    
    try:
        age_int = int(age) if age else 0
    except ValueError:
        age_int = 0
        
    hospital.add_patient(name, age_int, gender, blood_group, contact, email, address, assigned_doctor, status)
    return redirect(url_for('index'))

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    name = request.form.get('name')
    dept_name = request.form.get('dept_name')
    specialization = request.form.get('specialization', '')
    experience = request.form.get('experience', 0)
    qualification = request.form.get('qualification', '')
    contact = request.form.get('contact', '')
    email = request.form.get('email', '')

    try:
        exp_int = int(experience) if experience else 0
    except ValueError:
        exp_int = 0

    hospital.add_department(dept_name)  # Ensure department exists
    hospital.add_doctor(name, dept_name, specialization, exp_int, qualification, contact, email)
    return redirect(url_for('index'))

@app.route('/add_department', methods=['POST'])
def add_department():
    name = request.form.get('name')
    head = request.form.get('head', '')
    total_beds = request.form.get('total_beds', 0)
    contact = request.form.get('contact', '')
    
    try:
        beds_int = int(total_beds) if total_beds else 0
    except ValueError:
        beds_int = 0
        
    hospital.add_department(name, head, beds_int, contact)
    return redirect(url_for('index'))

@app.route('/book_appointment', methods=['POST'])
def book_appointment():
    try:
        patient_id = int(request.form.get('patient_id'))
        doctor_id = int(request.form.get('doctor_id'))
    except (ValueError, TypeError):
        return "Patient ID and Doctor ID must be numeric.", 400

    date = request.form.get('date')
    time = request.form.get('time', '')
    app_type = request.form.get('app_type', 'Consultation')

    if patient_id not in hospital.patients:
        return f"Patient ID {patient_id} not found.", 400
    if doctor_id not in hospital.doctors:
        return f"Doctor ID {doctor_id} not found.", 400

    hospital.book_appointment(patient_id, doctor_id, date, time, app_type)
    return redirect(url_for('index'))

@app.route('/complete_appointment/<int:app_id>', methods=['POST'])
def complete_appointment(app_id):
    hospital.complete_appointment(app_id)
    return redirect(url_for('index'))

@app.route('/remove_appointment/<int:app_id>', methods=['POST'])
def remove_appointment(app_id):
    hospital.remove_appointment(app_id) # Acts as cancel per prompt definitions
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)