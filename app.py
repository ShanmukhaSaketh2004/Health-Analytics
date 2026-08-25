import streamlit as st
import pandas as pd
from crud_operations import *
import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Smart Health Analytics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- HELPER FUNCTIONS ---
def show_data(data, columns):
    """Displays data in a formatted DataFrame if data exists."""
    if data:
        df = pd.DataFrame(data, columns=columns)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No data available to display.")

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("📋 Navigation")
choice = st.sidebar.radio("Go to", [
    "Home", "Patients", "Doctors", "Specializations", "Appointments", "Devices", "Vitals", "Analytics"
])

# --- MAIN PAGE CONTENT ---
st.title("🏥 Smart Health Analytics System")

# --- HOME PAGE ---
if choice == "Home":
    st.header("Welcome to the Dashboard!")
    st.write("Use the navigation panel on the left to manage different parts of the health system.")
    try:
        st.image("images/Homepage.png")
    except FileNotFoundError:
        st.error("Error: 'images/Homepage.png' not found. Make sure the image is in the correct directory.")

# --- PATIENTS SECTION ---
elif choice == "Patients":
    st.header("Patient Management")
    tabs = st.tabs(["View Patients", "Add Patient", "Update Patient", "Delete Patient"])
    
    with tabs[0]: # View
        st.subheader("All Patients")
        patients = get_all_patients()
        show_data(patients, ["ID", "Name", "Age", "Gender", "Email"])

    with tabs[1]: # Add
        st.subheader("Add a New Patient")
        with st.form("add_patient_form", clear_on_submit=True):
            name = st.text_input("Full Name", placeholder="e.g., John Doe")
            age = st.number_input("Age", min_value=0, max_value=120, step=1)
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            email = st.text_input("Email Address", placeholder="e.g., john.doe@example.com")
            submitted = st.form_submit_button("Add Patient")
            if submitted:
                add_patient(name, age, gender, email)
                st.success(f"Patient '{name}' added successfully!")

    with tabs[2]: # Update
        st.subheader("Update Patient Email")
        patients = get_all_patients()
        if patients:
            patient_list = {f"{p[0]} - {p[1]}": p[0] for p in patients}
            selected_patient_key = st.selectbox("Select Patient", options=list(patient_list.keys()))
            patient_id = patient_list[selected_patient_key]
            new_email = st.text_input("New Email", key=f"update_email_{patient_id}")
            if st.button("Update Email"):
                update_patient_email(patient_id, new_email)
                st.success(f"Email updated for Patient ID {patient_id}.")
        else:
            st.warning("No patients available to update.")

    with tabs[3]: # Delete
        st.subheader("Delete a Patient")
        st.warning("⚠️ Deleting a patient will also delete all their associated appointments, devices, and vitals if cascading delete is enabled in the database.", icon="🔥")
        patients = get_all_patients()
        if patients:
            patient_list = {f"{p[0]} - {p[1]}": p[0] for p in patients}
            selected_patient_to_delete_key = st.selectbox("Select Patient to Delete", options=list(patient_list.keys()))
            if st.button("Delete Patient Permanently"):
                patient_id = patient_list[selected_patient_to_delete_key]
                try:
                    delete_patient(patient_id)
                    st.success(f"Patient ID {patient_id} deleted successfully.")
                except Exception as e:
                    st.error(f"Error deleting patient. This may be due to existing related records (appointments, vitals). Details: {e}")
        else:
            st.warning("No patients available to delete.")

# --- DOCTORS SECTION ---
elif choice == "Doctors":
    st.header("Doctor Management")
    tabs = st.tabs(["View Doctors", "Add Doctor", "Update Specialization", "Delete Doctor"])

    specializations = get_all_specializations()
    spec_dict = {s[1]: s[0] for s in specializations}

    with tabs[0]: # View
        st.subheader("All Doctors")
        doctors = get_all_doctors()
        show_data(doctors, ["ID", "Name", "Specialization ID"])

    with tabs[1]: # Add
        st.subheader("Add a New Doctor")
        with st.form("add_doctor_form", clear_on_submit=True):
            name = st.text_input("Doctor's Full Name")
            if spec_dict:
                spec_name = st.selectbox("Specialization", options=list(spec_dict.keys()))
                submitted = st.form_submit_button("Add Doctor")
                if submitted:
                    add_doctor(name, spec_dict[spec_name])
                    st.success(f"Doctor '{name}' added successfully!")
            else:
                st.warning("Please add a specialization first before adding a doctor.")
    
    with tabs[2]: # Update
        st.subheader("Update Doctor's Specialization")
        doctors = get_all_doctors()
        if doctors and spec_dict:
            doctor_list = {f"{d[0]} - {d[1]}": d[0] for d in doctors}
            selected_doctor_key = st.selectbox("Select Doctor", options=list(doctor_list.keys()))
            
            new_spec_name = st.selectbox("New Specialization", options=list(spec_dict.keys()), key="update_spec")
            if st.button("Update Specialization"):
                doctor_id = doctor_list[selected_doctor_key]
                spec_id = spec_dict[new_spec_name]
                update_doctor_specialization(doctor_id, spec_id)
                st.success(f"Specialization updated for Doctor ID {doctor_id}.")
        else:
            st.warning("No doctors or specializations available to perform an update.")

    with tabs[3]: # Delete
        st.subheader("Delete a Doctor")
        doctors = get_all_doctors()
        if doctors:
            doctor_list = {f"{d[0]} - {d[1]}": d[0] for d in doctors}
            selected_doctor_to_delete_key = st.selectbox("Select Doctor to Delete", options=list(doctor_list.keys()))
            if st.button("Delete Doctor Permanently"):
                doctor_id = doctor_list[selected_doctor_to_delete_key]
                try:
                    delete_doctor(doctor_id)
                    st.success(f"Doctor ID {doctor_id} deleted successfully.")
                except Exception as e:
                    st.error(f"Error: Could not delete doctor. They may have appointments scheduled. Details: {e}")
        else:
            st.warning("No doctors available to delete.")

# --- SPECIALIZATIONS SECTION ---
elif choice == "Specializations":
    st.header("Medical Specializations")
    tabs = st.tabs(["View Specializations", "Add Specialization"])

    with tabs[0]:
        st.subheader("All Specializations")
        specializations = get_all_specializations()
        show_data(specializations, ["ID", "Name"])

    with tabs[1]:
        st.subheader("Add a New Specialization")
        with st.form("add_spec_form", clear_on_submit=True):
            name = st.text_input("Specialization Name", placeholder="e.g., Cardiology")
            if st.form_submit_button("Add Specialization"):
                add_specialization(name)
                st.success(f"Specialization '{name}' added.")

# --- APPOINTMENTS SECTION ---
elif choice == "Appointments":
    st.header("Appointment Management")
    tabs = st.tabs(["View Appointments", "Book Appointment"])

    with tabs[0]:
        st.subheader("All Appointments")
        appointments = get_all_appointments()
        show_data(appointments, ["ID", "Patient ID", "Doctor ID", "Date", "Reason"])
    
    with tabs[1]:
        st.subheader("Book a New Appointment")
        patients = get_all_patients()
        doctors = get_all_doctors()
        
        if patients and doctors:
            patient_list = {f"{p[0]} - {p[1]}": p[0] for p in patients}
            doctor_list = {f"{d[0]} - {d[1]}": d[0] for d in doctors}
            
            with st.form("add_appt_form", clear_on_submit=True):
                patient_key = st.selectbox("Select Patient", options=list(patient_list.keys()))
                doctor_key = st.selectbox("Select Doctor", options=list(doctor_list.keys()))
                date = st.date_input("Appointment Date", min_value=datetime.date.today())
                time = st.time_input("Appointment Time")
                reason = st.text_area("Reason for Appointment")
                
                if st.form_submit_button("Book Appointment"):
                    patient_id = patient_list[patient_key]
                    doctor_id = doctor_list[doctor_key]
                    appointment_datetime = datetime.datetime.combine(date, time)
                    add_appointment(patient_id, doctor_id, appointment_datetime, reason)
                    st.success("Appointment booked successfully!")
        else:
            st.warning("Please add patients and doctors before booking an appointment.")

# --- DEVICES SECTION ---
elif choice == "Devices":
    st.header("Device Management")
    tabs = st.tabs(["View Devices", "Assign Device to Patient"])

    with tabs[0]:
        st.subheader("All Registered Devices")
        devices = get_all_devices()
        show_data(devices, ["Device ID", "Patient ID", "Device Type", "Device Serial"])

    with tabs[1]:
        st.subheader("Assign a New Device")
        patients = get_all_patients()
        if patients:
            patient_list = {f"{p[0]} - {p[1]}": p[0] for p in patients}
            with st.form("add_device_form", clear_on_submit=True):
                patient_key = st.selectbox("Select Patient", options=list(patient_list.keys()))
                device_type = st.text_input("Device Type", placeholder="e.g., Heart Rate Monitor")
                device_serial = st.text_input("Device Serial Number", placeholder="e.g., HRM-12345")
                
                if st.form_submit_button("Assign Device"):
                    patient_id = patient_list[patient_key]
                    add_device(patient_id, device_type, device_serial)
                    st.success(f"Device assigned to Patient ID {patient_id} successfully!")
        else:
            st.warning("Please add a patient before assigning a device.")

# --- VITALS SECTION ---
elif choice == "Vitals":
    st.header("Vitals Management")
    tabs = st.tabs(["View All Vitals", "Record New Vitals"])

    with tabs[0]:
        st.subheader("All Vital Records")
        vitals = get_all_vitals()
        show_data(vitals, ["Vitals ID", "Patient ID", "Device ID", "Timestamp", "Heart Rate", "Glucose Level", "Temperature"])

    with tabs[1]:
        st.subheader("Record New Vitals for a Patient")
        patients = get_all_patients()
        devices = get_all_devices()

        if patients and devices:
            patient_list = {f"{p[0]} - {p[1]}": p[0] for p in patients}
            device_list = {f"{d[0]} ({d[2]})": d[0] for d in devices}

            with st.form("add_vitals_form", clear_on_submit=True):
                patient_key = st.selectbox("Select Patient", options=list(patient_list.keys()))
                device_key = st.selectbox("Select Device", options=list(device_list.keys()))
                
                timestamp = st.date_input("Timestamp", value=datetime.datetime.now())
                heart_rate = st.number_input("Heart Rate (bpm)", min_value=0, step=1)
                glucose_level = st.number_input("Glucose Level (mg/dL)", min_value=0.0, format="%.2f")
                temperature = st.number_input("Temperature (°C)", min_value=0.0, format="%.2f")

                if st.form_submit_button("Record Vitals"):
                    patient_id = patient_list[patient_key]
                    device_id = device_list[device_key]
                    add_vitals(patient_id, device_id, timestamp, heart_rate, glucose_level, temperature)
                    st.success(f"Vitals recorded for Patient ID {patient_id} successfully!")
        else:
            st.warning("Please add patients and devices before recording vitals.")

# ------------------ ANALYTICS ------------------
elif choice == "Analytics":
    st.header("📊 Health Analytics Reports")
    tabs = st.tabs([
        "Top Patients (Abnormal Readings)",
        "Vitals Count per Device"
    ])

    #1. Top Patients with Abnormal Vitals
    with tabs[0]:
        st.subheader("Top Patients with Abnormal Vitals")
        query = """
        SELECT 
            v.vitals_id,
            p.name AS patient_name,
            v.timestamp,
            v.heart_rate,
            v.glucose_level,
            v.temperature,
            d.device_type
        FROM vitals v
        JOIN patients p ON v.patient_id = p.patient_id
        JOIN devices d ON v.device_id = d.device_id
        WHERE 
            v.heart_rate < 60 OR v.heart_rate > 100
            OR v.glucose_level < 70 OR v.glucose_level > 140
            OR v.temperature < 36 OR v.temperature > 37.5;
        """
        df = run_query(query)
        st.dataframe(df, use_container_width=True)

    # 2. Vitals Count per Device Type
    with tabs[1]:
        st.subheader("Total Vital Readings per Device Type")
        query = """
        SELECT 
            d.device_type,
            COUNT(v.vitals_id) AS total_vital_readings
        FROM devices d
        JOIN vitals v ON d.device_id = v.device_id
        GROUP BY d.device_type
        ORDER BY total_vital_readings DESC;
        """
        df = run_query(query)
        st.bar_chart(df.set_index("device_type"))