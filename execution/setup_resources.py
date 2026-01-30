import auth_google
import sys

def create_sheet(title):
    service = auth_google.get_sheets_service()
    if not service:
        return None
    
    formatted_title = f"{title} (Proposal Generator)"
    spreadsheet = {
        'properties': {
            'title': formatted_title
        }
    }
    spreadsheet = service.spreadsheets().create(body=spreadsheet, fields='spreadsheetId').execute()
    spreadsheet_id = spreadsheet.get('spreadsheetId')
    
    # Add Headers
    headers = [["First Name", "Last Name", "Company", "Website", "Problem", "Solution", "Scope", "Cost", "Timeline", "Status", "Proposal Link"]]
    body = {
        'values': headers
    }
    service.spreadsheets().values().update(
        spreadsheetId=spreadsheet_id, range="A1:K1",
        valueInputOption="USER_ENTERED", body=body).execute()
        
    return spreadsheet_id

def create_slide(title):
    service = auth_google.get_slides_service()
    if not service:
        return None
        
    formatted_title = f"{title} (Template)"
    presentation = {
        'title': formatted_title
    }
    presentation = service.presentations().create(body=presentation, fields='presentationId').execute()
    presentation_id = presentation.get('presentationId')
    
    # Create a slide with placeholders (basic)
    requests = [
        {
            'createSlide': {
                'objectId': 'template_slide_1',
                'slideLayoutReference': {
                    'predefinedLayout': 'TITLE_AND_BODY'
                },
                'placeholderIdMappings': [
                    {
                        'layoutPlaceholder': {
                            'type': 'TITLE',
                            'index': 0
                        },
                        'objectId': 'title_textbox'
                    },
                    {
                        'layoutPlaceholder': {
                            'type': 'BODY',
                            'index': 0
                        },
                        'objectId': 'body_textbox'
                    }
                ]
            }
        },
        {
            'insertText': {
                'objectId': 'title_textbox',
                'text': 'Proposal for {{Company}}'
            }
        },
        {
            'insertText': {
                'objectId': 'body_textbox',
                'text': 'Problem:\n{{Problem}}\n\nSolution:\n{{Solution}}\n\nCost: {{Cost}}\nTimeline: {{Timeline}}'
            }
        }
    ]
    
    service.presentations().batchUpdate(presentationId=presentation_id, body={'requests': requests}).execute()
    return presentation_id

def main():
    print("Authenticating (your browser may open)...")
    
    print("\nDid you define a name? Using default 'My Proposal App'.")
    base_name = "My Proposal App"
    
    print("Creating Google Sheet...")
    sheet_id = create_sheet(base_name)
    if sheet_id:
        print(f"SUCCESS! Sheet Created: https://docs.google.com/spreadsheets/d/{sheet_id}")
        print(f"Sheet ID: {sheet_id}")
    else:
        print("Failed to create Sheet.")

    print("\nCreating Google Slide Template...")
    slide_id = create_slide(base_name)
    if slide_id:
        print(f"SUCCESS! Template Created: https://docs.google.com/presentation/d/{slide_id}")
        print(f"Template ID: {slide_id}")
    else:
        print("Failed to create Slide.")

    if sheet_id and slide_id:
        print("\n\nSETUP COMPLETE!")
        print(f"Run the monitor command:\npython execution/monitor_sheet.py --sheet_id {sheet_id} --template_id {slide_id}")

if __name__ == '__main__':
    main()
