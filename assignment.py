schedule = [
     {'ssn': 11122, 'patient_name': "John Doe"},
     {'ssn': 33344, 'patient_name': "Jane Smith"},
     {'ssn': 55566, 'patient_name': "Emily Blunt"}
 ]

arrived = [11122, 55566, 77788]
def create_patient_index(daily_schedule):
    return {patient['ssn']: patient['patient_name'] for patient in daily_schedule}
def audit_check_ins(patient_index, arrived_ssns):
    patient_index = set(patient_index.keys())
    arrived_ssns = set(arrived_ssns)
    missed_appointments = patient_index - arrived_ssns
    walk_in_patients = arrived_ssns - patient_index
    return missed_appointments, walk_in_patients
def list_no_shows(patient_index, missed_set):
    return sorted([f"NO-SHOW: {patient_index[ssn].upper()}" for ssn in missed_set])
patient_index = create_patient_index(schedule)
missed_appointments, walk_in_patients = audit_check_ins(patient_index, arrived)
report = list_no_shows(patient_index, missed_appointments)

print("Missed Appointments:", missed_appointments)
print("Walk-ins:", walk_in_patients)
print("Report:", report)