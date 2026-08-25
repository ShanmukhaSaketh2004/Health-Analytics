
from crud_operations import *

def show_menu():
    print("""
======== Smart Health Analytics CLI ========
1. Add Patient
2. View Patients
3. Update Patient Email
4. Delete Patient
5. Add Doctor
6. View Doctors
7. Update Doctor Specialization
8. Delete Doctor
9. Add Appointment
10. View Appointments
11. Update Appointment Reason
12. Delete Appointment
13. Add Device
14. View Devices
15. Update Device Serial
16. Delete Device
17. Add Vital Record
18. View Vitals
19. Update Heart Rate
20. Delete Vital Record
21. Add Specialization
22. View Specializations
23. Update Specialization Name
24. Delete Specialization
0. Exit
===========================================
""")

def run_cli():
    while True:
        show_menu()
        choice = input("Enter choice: ")

        try:
            if choice == '1':
                add_patient(input("Name: "), int(input("Age: ")), input("Gender: "), input("Email: "))
            elif choice == '2':
                [print(p) for p in get_all_patients()]
            elif choice == '3':
                update_patient_email(int(input("Patient ID: ")), input("New Email: "))
            elif choice == '4':
                delete_patient(int(input("Patient ID: ")))
            elif choice == '5':
                add_doctor(input("Doctor Name: "), int(input("Specialization ID: ")))
            elif choice == '6':
                [print(d) for d in get_all_doctors()]
            elif choice == '7':
                update_doctor_specialization(int(input("Doctor ID: ")), int(input("New Specialization ID: ")))
            elif choice == '8':
                delete_doctor(int(input("Doctor ID: ")))
            elif choice == '9':
                add_appointment(
                    int(input("Patient ID: ")),
                    int(input("Doctor ID: ")),
                    input("Date (YYYY-MM-DD HH:MM:SS): "),
                    input("Reason: ")
                )
            elif choice == '10':
                [print(a) for a in get_all_appointments()]
            elif choice == '11':
                update_appointment_reason(int(input("Appointment ID: ")), input("New Reason: "))
            elif choice == '12':
                delete_appointment(int(input("Appointment ID: ")))
            elif choice == '13':
                add_device(
                    int(input("Patient ID: ")),
                    input("Device Type: "),
                    input("Device Serial: ")
                )
            elif choice == '14':
                [print(d) for d in get_all_devices()]
            elif choice == '15':
                update_device_serial(int(input("Device ID: ")), input("New Serial: "))
            elif choice == '16':
                delete_device(int(input("Device ID: ")))
            elif choice == '17':
                add_vitals(
                    int(input("Patient ID: ")),
                    int(input("Device ID: ")),
                    input("Timestamp (YYYY-MM-DD HH:MM:SS): "),
                    int(input("Heart Rate: ")),
                    float(input("Glucose Level: ")),
                    float(input("Temperature: "))
                )
            elif choice == '18':
                [print(v) for v in get_all_vitals()]
            elif choice == '19':
                update_heart_rate(int(input("Vitals ID: ")), int(input("New Heart Rate: ")))
            elif choice == '20':
                delete_vitals(int(input("Vitals ID: ")))
            elif choice == '21':
                add_specialization(input("Specialization Name: "))
            elif choice == '22':
                [print(s) for s in get_all_specializations()]
            elif choice == '23':
                update_specialization_name(int(input("Specialization ID: ")), input("New Name: "))
            elif choice == '24':
                delete_specialization(int(input("Specialization ID: ")))
            elif choice == '0':
                print("Thank you for using Smart Health Analytics System!")
                break
            else:
                print("Invalid choice. Please try again.")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == '__main__':
    run_cli()