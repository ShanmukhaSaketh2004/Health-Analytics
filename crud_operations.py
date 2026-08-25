from db_config import get_connection
import mysql.connector
import pandas as pd

def db_transaction(query, params=None):
    """
    Handles a single database transaction (INSERT, UPDATE, DELETE).
    """
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        print("Success: The operation was completed successfully.")
        return True
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
        # In a real app, you might want to log this error to a file
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def db_fetch(query, params=None):
    """
    Handles fetching data from the database (SELECT).
    """
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        results = cursor.fetchall()
        return results
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
        return [] # Return an empty list on error
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def run_query(query, params=None):
    """
    Runs a SELECT query and returns results as a Pandas DataFrame.
    Useful for analytics/joins where column names matter.
    """
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)  # get column names
        cursor.execute(query, params)
        results = cursor.fetchall()
        df = pd.DataFrame(results) if results else pd.DataFrame()
        return df
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
        return pd.DataFrame()
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
            
def add_patient(name, age, gender, email):
    query = "INSERT INTO patients (name, age, gender, email) VALUES (%s, %s, %s, %s)"
    db_transaction(query, (name, age, gender, email))

def get_all_patients():
    query = "SELECT * FROM patients"
    return db_fetch(query)

def update_patient_email(patient_id, new_email):
    query = "UPDATE patients SET email = %s WHERE patient_id = %s"
    db_transaction(query, (new_email, patient_id))

def delete_patient(patient_id):
    query = "DELETE FROM patients WHERE patient_id = %s"
    db_transaction(query, (patient_id,))

#  DOCTORS

def add_doctor(doctor_name, specialization_id):
    query = "INSERT INTO doctors (doctor_name, specialization_id) VALUES (%s, %s)"
    db_transaction(query, (doctor_name, specialization_id))

def get_all_doctors():
    query = "SELECT * FROM doctors"
    return db_fetch(query)

def update_doctor_specialization(doctor_id, specialization_id):
    query = "UPDATE doctors SET specialization_id = %s WHERE doctor_id = %s"
    db_transaction(query, (specialization_id, doctor_id))

def delete_doctor(doctor_id):
    query = "DELETE FROM doctors WHERE doctor_id = %s"
    db_transaction(query, (doctor_id,))


#  APPOINTMENTS

def add_appointment(patient_id, doctor_id, appointment_date, reason):
    query = "INSERT INTO appointments (patient_id, doctor_id, appointment_date, reason) VALUES (%s, %s, %s, %s)"
    db_transaction(query, (patient_id, doctor_id, appointment_date, reason))

def get_all_appointments():
    query = "SELECT * FROM appointments"
    return db_fetch(query)

def update_appointment_reason(appointment_id, reason):
    query = "UPDATE appointments SET reason = %s WHERE appointment_id = %s"
    db_transaction(query, (reason, appointment_id))

def delete_appointment(appointment_id):
    query = "DELETE FROM appointments WHERE appointment_id = %s"
    db_transaction(query, (appointment_id,))


#  DEVICES

def add_device(patient_id, device_type, device_serial):
    query = "INSERT INTO devices (patient_id, device_type, device_serial) VALUES (%s, %s, %s)"
    db_transaction(query, (patient_id, device_type, device_serial))

def get_all_devices():
    query = "SELECT * FROM devices"
    return db_fetch(query)

def update_device_serial(device_id, new_serial):
    query = "UPDATE devices SET device_serial = %s WHERE device_id = %s"
    db_transaction(query, (new_serial, device_id))

def delete_device(device_id):
    query = "DELETE FROM devices WHERE device_id = %s"
    db_transaction(query, (device_id,))


#  VITALS

def add_vitals(patient_id, device_id, timestamp, heart_rate, glucose_level, temperature):
    query = "INSERT INTO vitals (patient_id, device_id, timestamp, heart_rate, glucose_level, temperature) VALUES (%s, %s, %s, %s, %s, %s)"
    db_transaction(query, (patient_id, device_id, timestamp, heart_rate, glucose_level, temperature))

def get_all_vitals():
    query = "SELECT * FROM vitals"
    return db_fetch(query)

def update_heart_rate(vitals_id, heart_rate):
    query = "UPDATE vitals SET heart_rate = %s WHERE vitals_id = %s"
    db_transaction(query, (heart_rate, vitals_id))

def delete_vitals(vitals_id):
    query = "DELETE FROM vitals WHERE vitals_id = %s"
    db_transaction(query, (vitals_id,))

#  SPECIALIZATIONS

def add_specialization(name):
    query = "INSERT INTO specializations (specialization_name) VALUES (%s)"
    db_transaction(query, (name,))

def get_all_specializations():
    query = "SELECT * FROM specializations"
    return db_fetch(query)

def update_specialization_name(specialization_id, name):
    query = "UPDATE specializations SET specialization_name = %s WHERE specialization_id = %s"
    db_transaction(query, (name, specialization_id))

def delete_specialization(specialization_id):
    query = "DELETE FROM specializations WHERE specialization_id = %s"
    db_transaction(query, (specialization_id,))
