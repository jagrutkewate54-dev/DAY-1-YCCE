# DAY-1-YCCE

A beginner-friendly Streamlit web app demonstrating common Streamlit widgets, charts, forms, CSV uploads, images, and video embedding.

## Features

- Personalized greeting
- Random line and bar charts
- Navigation sidebar
- Sample image and YouTube video
- CSV file upload and data preview
- Text, number, slider, select, multiselect, radio, checkbox, and form inputs
- Conditional detail and view displays

## Requirements

- Python 3.9 or newer
- Packages listed in `requirements.txt`

## Installation

```bash
git clone https://github.com/jagrutkewate54-dev/DAY-1-YCCE.git
cd DAY-1-YCCE
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the virtual environment with:

```bash
.venv\Scripts\activate
```

## Run the App

```bash
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`, that you can open in a browser.

## Project Structure

```text
.
├── app.py           # Streamlit application
├── requirements.txt # Python dependencies
└── README.md        # Project documentation
```

## Usage

Enter a name and select **Greet** to display a greeting. Explore the sidebar and widgets in the app, upload a CSV file to preview its contents, or switch between the chart and table view options.
