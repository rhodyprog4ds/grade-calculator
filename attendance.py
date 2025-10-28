import gspread
import os
import pandas as pd

def get_attendance_csv():
    # Checks API access to google sheets
    gc = gspread.service_account(filename=os.getenv("GOOGLE_SHEETS_CREDS"))

    # Open the google sheet using our API
    wks = gc.open("CSC_310-In-ClassGradingPoints").sheet1

    # Saves all data as a list of dictionaries
    data = wks.get_all_records()

    # Initializes an empty dictionary to hold all cleaned student data
    class_dict = {}

    # Loops through each row of the google sheet as a dictionary with the keys as the headers
    for row in range(len(data)):
        # Student dictionary is saved by each row
        student_dict = data[row]

        # Saves a students github username, removes unneeded keys, and adds to the class dictionary (with github username as key)
        github_username = student_dict['gh_username']
        student_dict.pop('Student', None)
        student_dict.pop('gh_username', None)
        class_dict[github_username] = student_dict

    # Returns the cleaned dictionary of all students
    return class_dict

def get_student_attendance(class_dict, github_username):
    
    # Checks if the given github username is in the class dictionary
    if github_username in class_dict:
        # Gets the specific student dictionary
        student_dict = class_dict[github_username]

        # Convert the dictionary to a DataFrame
        df = pd.DataFrame(list(student_dict.items()), columns=['date', 'evaluation'])

        # Save to CSV
        df.to_csv('participation.csv', index=False)
            

def main():
    # Creates Attendance CSV
    class_dict = get_attendance_csv()

    # Creates long CSV for given student
    get_student_attendance(class_dict, "JavRamirezz")

# Runs the main function
main()