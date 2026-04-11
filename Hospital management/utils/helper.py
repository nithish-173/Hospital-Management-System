import json
import os
from datetime import datetime

# -----------------------------
# ID GENERATOR
# -----------------------------
def generate_id(prefix, existing_ids):
    """
    Generate unique ID like PAT001, DOC002
    """
    num = len(existing_ids) + 1
    return f"{prefix}{str(num).zfill(3)}"


# -----------------------------
# DATE VALIDATION
# -----------------------------
def validate_date(date_text):
    """
    Validate date format YYYY-MM-DD
    """
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# -----------------------------
# SAVE DATA TO JSON
# -----------------------------
def save_data(file_path, data):
    """
    Save dictionary data to JSON file
    """
    try:
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
        print("Data saved successfully!")
    except Exception as e:
        print("Error saving data:", e)


# -----------------------------
# LOAD DATA FROM JSON
# -----------------------------
def load_data(file_path):
    """
    Load data from JSON file
    """
    if not os.path.exists(file_path):
        return {}

    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except Exception as e:
        print("Error loading data:", e)
        return {}


# -----------------------------
# DISPLAY MENU
# -----------------------------
def display_menu():
    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. Add Doctor")
    print("3. Add Department")
    print("4. Book Appointment")
    print("5. View Patients")
    print("6. View Doctors")
    print("7. View Appointments")
    print("0. Exit")


# -----------------------------
# INPUT VALIDATION
# -----------------------------
def get_valid_input(prompt, input_type=int):
    """
    Ensure valid input type (int/string)
    """
    while True:
        try:
            return input_type(input(prompt))
        except ValueError:
            print("Invalid input! Try again.")


# -----------------------------
# FORMAT DISPLAY
# -----------------------------
def print_line():
    print("-" * 50)