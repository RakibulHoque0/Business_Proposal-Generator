import auth_google
import sys

SHEET_ID = "1b1ePeMmbmbhPT3GBTCQfmpKujf3YijOLcg0reKrHyc0"

def add_test_row():
    service = auth_google.get_sheets_service()
    if not service:
        print("Auth failed")
        return

    # Headers: First Name, Last Name, Company, Website, Problem, Solution, Scope, Cost, Timeline, Status, Proposal Link
    values = [[
        "Alice", "Tester", "TestCorp", "https://example.com", 
        "Manual data entry is slow", "Automated Python Scripts", 
        "Full automation of data pipeline", "$5,000", "2 weeks", 
        "", "" # Status is empty to trigger processing
    ]]
    
    body = {'values': values}
    
    # Append to Sheet1
    result = service.spreadsheets().values().append(
        spreadsheetId=SHEET_ID, range="Sheet1!A2",
        valueInputOption="USER_ENTERED", body=body).execute()
        
    print(f"Test row added. {result.get('updates').get('updatedCells')} cells updated.")

if __name__ == '__main__':
    add_test_row()
