import argparse
import json
import sys
import auth_google

def create_presentation(drive_service, title, template_id):
    """Copies the template to create a new presentation."""
    body = {
        'name': title
    }
    drive_response = drive_service.files().copy(
        fileId=template_id, body=body).execute()
    presentation_copy_id = drive_response.get('id')
    return presentation_copy_id

def replace_text(slides_service, presentation_id, replacements):
    """Executes batchUpdate to replace text placeholders."""
    requests = []
    for key, value in replacements.items():
        # Clean key and value
        search_text = "{{" + str(key) + "}}"
        replace_text = str(value) if value else ""
        
        requests.append({
            'replaceAllText': {
                'containsText': {
                    'text': search_text,
                    'matchCase': False
                },
                'replaceText': replace_text
            }
        })

    if not requests:
        return

    body = {
        'requests': requests
    }
    response = slides_service.presentations().batchUpdate(
        presentationId=presentation_id, body=body).execute()
    return response

def generate_proposal(data, template_id, name, tone=None):
    if tone:
        data['Tone'] = tone

    print("Authenticating...", file=sys.stderr)
    drive_service = auth_google.get_drive_service()
    slides_service = auth_google.get_slides_service()

    if not drive_service or not slides_service:
        print("Failed to authenticate. Check credentials.", file=sys.stderr)
        return None

    print(f"Creating presentation '{name}' from template...", file=sys.stderr)
    try:
        presentation_id = create_presentation(drive_service, name, template_id)
        print(f"Created Presentation ID: {presentation_id}", file=sys.stderr)

        print("Replacing placeholders...", file=sys.stderr)
        replace_text(slides_service, presentation_id, data)

        return f"https://docs.google.com/presentation/d/{presentation_id}"
        
    except Exception as e:
        print(f"Error during execution: {e}", file=sys.stderr)
        return None

def main():
    parser = argparse.ArgumentParser(description='Generate Google Slides Proposal.')
    parser.add_argument('--data', required=True, help='Path to JSON data file')
    parser.add_argument('--tone', help='Brand tone description')
    parser.add_argument('--template', required=True, help='Template Presentation ID')
    parser.add_argument('--name', required=True, help='Output Presentation Name')
    
    args = parser.parse_args()

    # Load Data
    try:
        with open(args.data, 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading JSON data: {e}", file=sys.stderr)
        sys.exit(1)

    url = generate_proposal(data, args.template, args.name, args.tone)
    if url:
        print(url)
    else:
        sys.exit(1)

if __name__ == '__main__':
    main()
