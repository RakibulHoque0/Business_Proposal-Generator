import sys
import argparse
import time
import auth_google
from analyze_tone import analyze_tone
from create_proposal import generate_proposal

def get_sheet_data(service, spreadsheet_id, range_name):
    result = service.spreadsheets().values().get(
        spreadsheetId=spreadsheet_id, range=range_name).execute()
    return result.get('values', [])

def update_sheet_cell(service, spreadsheet_id, range_name, value):
    body = {
        'values': [[value]]
    }
    service.spreadsheets().values().update(
        spreadsheetId=spreadsheet_id, range=range_name,
        valueInputOption="USER_ENTERED", body=body).execute()

def update_row_status(service, spreadsheet_id, row_index, status_col_index, link_col_index, status, link):
    # A1 notation calculations
    # Assuming columns are A=0, B=1, ...
    # This is a bit brittle, finding column letters is safer but let's assume standard layout
    
    def get_col_letter(n):
        return chr(ord('A') + n)

    status_range = f"{get_col_letter(status_col_index)}{row_index + 1}"
    link_range = f"{get_col_letter(link_col_index)}{row_index + 1}"

    update_sheet_cell(service, spreadsheet_id, status_range, status)
    if link:
        update_sheet_cell(service, spreadsheet_id, link_range, link)

def process_sheet(spreadsheet_id, template_id):
    service = auth_google.get_sheets_service()
    if not service:
        print("Failed to authenticate Sheets service.")
        return

    # Read all data
    rows = get_sheet_data(service, spreadsheet_id, "Sheet1!A1:Z")
    
    if not rows:
        print("No data found.")
        return

    headers = rows[0]
    try:
        status_idx = headers.index("Status")
        link_idx = headers.index("Proposal Link")
        website_idx = headers.index("Website")
    except ValueError as e:
        print(f"Missing required columns: {e}. Ensure 'Status', 'Proposal Link', and 'Website' columns exist.")
        return

    print(f"Checking {len(rows)-1} rows for new proposals...")

    for i, row in enumerate(rows[1:], start=1):
        # Pad row if incomplete
        if len(row) <= status_idx:
            row.extend([""] * (status_idx - len(row) + 1))
        
        status = row[status_idx]
        
        if not status or status.lower() == "pending":
            print(f"Processing row {i+1}...")
            
            # Construct data dict from headers and row
            data = {}
            for h_idx, header in enumerate(headers):
                if h_idx < len(row):
                    data[header] = row[h_idx]
            
            # Analyze Tone
            website = row[website_idx] if website_idx < len(row) else ""
            tone = None
            if website:
                try:
                    tone = analyze_tone(website)
                except Exception as e:
                    print(f"Tone analysis failed: {e}")
            
            # Generate Proposal
            first_name = data.get("First Name", "Prospect")
            last_name = data.get("Last Name", "")
            company = data.get("Company", "Client")
            
            proposal_name = f"Proposal for {company} - {first_name} {last_name}"
            
            link = generate_proposal(data, template_id, proposal_name, tone)
            
            if link:
                print(f"Success! Link: {link}")
                update_row_status(service, spreadsheet_id, i, status_idx, link_idx, "Done", link)
            else:
                print("Failed to generate proposal.")
                update_row_status(service, spreadsheet_id, i, status_idx, link_idx, "Failed", "")

def main():
    parser = argparse.ArgumentParser(description='Monitor Sheet and Generate Proposals')
    parser.add_argument('--sheet_id', required=True, help='Google Sheet ID')
    parser.add_argument('--template_id', required=True, help='Google Slide Template ID')
    args = parser.parse_args()

    process_sheet(args.sheet_id, args.template_id)

if __name__ == '__main__':
    main()
