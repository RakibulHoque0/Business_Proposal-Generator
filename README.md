# 🚀 AI Proposal Generator

A Python-based automation tool that generates customized, brand-aware sales proposals using Google Sheets and Google Slides.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Google APIs](https://img.shields.io/badge/Google_Cloud-Slides_&_Sheets-green)
![Status](https://img.shields.io/badge/Status-Active-success)

## 📋 Overview

This tool streamlines the sales process by connecting a **Google Sheets** "Command Center" to a **Google Slides** template system. It functionality includes:
1.  **Monitors** a Google Sheet for new proposal requests.
2.  **Analyzes** the prospect's website to determine brand tone (using web scraping/AI).
3.  **Generates** a custom Slide Deck from a template, replacing placeholders with prospect-specific data.
4.  **Updates** the Sheet with the link to the generated proposal.

## 🛠️ Architecture

-   **`execution/monitor_sheet.py`**: The core orchestrator that polls the Google Sheet.
-   **`execution/analyze_tone.py`**: Extracts brand tone from website URLs.
-   **`execution/create_proposal.py`**: Handles the Google Slides API manipulation.
-   **`directives/`**: Contains Standard Operating Procedures (SOPs) for the workflow.

## 📦 Installation

### Prerequisites
-   Python 3.8+
-   A Google Cloud Project with Slides, Sheets, and Drive APIs enabled.

### Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/YOUR_USERNAME/proposal-generator.git
    cd proposal-generator
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Google Credentials**
    -   Create a project in [Google Cloud Console](https://console.cloud.google.com/).
    -   Enable **Drive**, **Slides**, and **Sheets** APIs.
    -   Create **OAuth Desktop** credentials and download the JSON file.
    -   Rename it to `credentials.json` and place it in the project root.
    -   *Note: Never commit your `credentials.json` file!*

## 🚀 Usage

1.  **Initialize Resources** (First Run Only)
    Run this script to automatically create your Google Sheet and Slide Template:
    ```bash
    python execution/setup_resources.py
    ```
    *Copy the Sheet ID and Template ID output by this script.*

2.  **Run the Monitor**
    ```bash
    python execution/monitor_sheet.py --sheet_id <YOUR_SHEET_ID> --template_id <YOUR_TEMPLATE_ID>
    ```

3.  **Generate Proposals**
    -   Go to your new Google Sheet.
    -   Add a row with prospect details (Company, Website, Problem, etc.).
    -   The script will automatically process the row and generate a link!

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
