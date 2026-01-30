# IMP-001: Proposal Generator

## Goal
Generate a customized Google Slides proposal based on prospect data and brand tone.

## Inputs
1. **Google Sheet**: Contains rows with `First Name`, `Last Name`, `Company`, `Website`, `Problem`, `Solution`, `Scope`, `Cost`, `Timeline`.
   - **Required Columns**: `Status`, `Proposal Link`, `Website`.
2. **Template ID**: ID of the Google Slides template.

## Tools / Scripts
1. **Sheet Monitor**: `execution/monitor_sheet.py`
   - **Input**: Spreadsheet ID, Template ID.
   - **Action**: Polls for rows with empty/pending Status.
   - **Output**: Updates Sheet with "Done" and the Proposal Link.
2. **Tone Analysis**: `execution/analyze_tone.py` (called internally)
3. **Slide Generation**: `execution/create_proposal.py` (called internally)

## Flow
1. **Setup**: User ensures `credentials.json` is present and runs the script.
2. **Monitor**: `python execution/monitor_sheet.py --sheet_id ID --template_id ID`
3. **Process**:
   - Script reads rows from the Sheet.
   - Checks `Status` column.
   - If empty/pending:
     - Scrapes `Website` for tone.
     - Generates Proposal using row data.
     - Updates `Status` to "Done" and filsl `Proposal Link`.
4. **Output**: Real-time logging to console and updates in the Sheet.

## Environment Variables
- `GOOGLE_CREDENTIALS_FILE`: Path to service account or OAuth credentials.
- `OPENAI_API_KEY`: For tone analysis (optional, defaults to mock if missing).
