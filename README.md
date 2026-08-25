# Health-Analytics

A full-stack, data-driven healthcare analytics platform built using **Python, Streamlit, and MySQL (Railway Cloud)**.

The system enables structured healthcare data management through a cloud-hosted MySQL database, providing complete CRUD functionality, secure database connectivity, and analytical insights through an interactive Streamlit interface.

---

# Project Overview

The **Smart Health Analytics System** is designed to manage and analyze healthcare-related information including:

- Patient records
- Doctor details
- Medical specializations
- Healthcare devices
- Appointment records
- Patient vital measurements

The application follows a full-stack architecture where a Streamlit-based frontend communicates with Python backend modules to perform database operations and generate healthcare insights.

---

# Features

- Cloud-hosted MySQL database using Railway
- Secure MySQL database connectivity
- Complete CRUD operations
- Normalized relational database design
- Interactive Streamlit dashboard
- Healthcare data management system
- SQL-based analytical queries
- Abnormal vital detection
- Device usage analytics

---

# Technology Stack

| Category | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Database | MySQL |
| Cloud Database | Railway |
| Database Connector | mysql-connector-python |
| Analytics | SQL Queries and Streamlit Visualization |

---

# System Architecture
             User
               |
               |
      Streamlit Interface
            app.py
               |
               |
      Python Backend Layer
               |
    -------------------------------------------------
    |                                               |
    db_config.py, crud_operations.py           Railway Cloud MySQL Database
---

# Database Design

The system uses a relational MySQL database designed with proper relationships and constraints.
<p align="center">
  <img src="images/3NF Schema.png" alt="ER Model" width="700"/>
</p>

## Main Entities

### Patients

Stores patient information:

- Patient ID
- Name
- Age
- Gender
- Email


### Doctors

Stores doctor information:

- Doctor ID
- Doctor Name
- Medical specialization


### Specializations

Stores medical specialization categories.

Examples:

- Cardiology
- Neurology
- General Medicine


### Devices

Stores healthcare monitoring device information:

- Device ID
- Device Type
- Device Serial Number
- Assigned Patient


### Appointments

Maintains patient-doctor appointment records:

- Appointment ID
- Patient
- Doctor
- Appointment Date
- Reason


### Vitals

Stores patient health measurements:

- Heart Rate
- Glucose Level
- Temperature
- Timestamp
- Device information

---

# Project Structure

## app.py

Main Streamlit application responsible for:

- Creating the user interface
- Handling user input
- Displaying database records
- Connecting UI components with backend functions


## main.py

Provides a command-line interface for database management.

Implemented operations:

- Add records
- View records
- Update records
- Delete records


## db_config.py

Handles database configuration and connection setup.

Responsibilities:

- Establish MySQL connection
- Manage database credentials
- Provide reusable connection functionality


## crud_operations.py

Contains reusable functions for interacting with the database.

Implemented CRUD operations for:

- Patients
- Doctors
- Devices
- Appointments
- Vitals
- Specializations

---

# CRUD Functionality

| Entity | Operations |
|---|---|
| Patients | Add, View, Update, Delete |
| Doctors | Add, View, Update, Delete |
| Devices | Add, View, Update, Delete |
| Appointments | Add, View, Update, Delete |
| Vitals | Add, View, Update, Delete |
| Specializations | Add, View, Update, Delete |

---

# Analytics Dashboard

The application provides healthcare analytics using SQL queries.

## Abnormal Vital Detection

The system identifies abnormal patient readings based on predefined health ranges.

### Detection Criteria

- Heart rate: < 60 or > 100 bpm
- Glucose level: < 70 or > 140 mg/dL
- Body temperature: < 36°C or > 37.5°C


The dashboard displays:

- Patient information
- Abnormal measurements
- Reading timestamp
- Device information


## Device Usage Analytics

The system analyzes device utilization by calculating:

- Total vital records collected
- Vital count per device type

The results are visualized through interactive Streamlit charts.

---

# Installation and Setup

## Prerequisites

Required:

- Python 3.8+
- MySQL Database
- Railway MySQL Instance


---

## Install Dependencies

Install required packages:

`pip install streamlit mysql-connector-python`
# Database Configuration

The application uses a MySQL database hosted on **Railway Cloud**.

## Configure Database Connection

Update the database credentials in `db_config.py` with your MySQL connection details.

Example:

```python
DB_HOST = "your-host"
DB_USER = "your-username"
DB_PASSWORD = "your-password"
DB_NAME = "health_db"
DB_PORT = "your-port"
```
Run Application
`streamlit run app.py`
