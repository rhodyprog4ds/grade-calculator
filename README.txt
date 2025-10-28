Here are direction to set-up your API to access successfully run this python file:

1. Go to https://console.cloud.google.com/
2. Create a new project under any name (I used 'sheets-access')
3. Go in the project, press the three lines on the top left, and click APIs and Services
4. On the left navigation bar, click Library, search for Google Sheets, and enable the API
5. Under where it said 'Library', click 'Credentials', and create a new service account (I named it gspread-access)
6. Once created, click on your service account, nav to the 'Keys' tab, create a new key (select JSON when asked)
7. A JSON file should download
8. In the JSON file, look for 'client email', copy the email, paste it in the Share Tab on the Google Sheets document (CSC 310 In-Class Grading Points)
9. Place the JSON file in a hidden folder to protect it (I called it .secrets)
10. Get the full path to your JSON file (I used the mac command realpath)
11. Set the environmental variable GOOGLE_SHEETS_CREDS to this path (I used this command):
    
    export GOOGLE_SHEETS_CREDS=/full/path/to/secrets/your-creds.json

12. Now everything should work!