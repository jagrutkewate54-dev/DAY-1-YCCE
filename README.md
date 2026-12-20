# Streamlit playground · CSV preview and interactive widgets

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

- Suggested environment: Python 3.11
- Packages listed in `requirements.txt`

## Installation

```bash
git clone https://github.com/jagrutkewate54-dev/DAY-1-YCCE.git
cd DAY-1-YCCE
python -m venv .venv
source .venv/bin/activate  # Linux or macOS
```

On Windows, activate the virtual environment with:

```bash
.venv\Scripts\Activate.ps1
```

## Run the App

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`, that you can open in a browser.

## Project Structure

```text
.
├── app.py           # Streamlit application
├── requirements.txt # Python dependencies
└── README.md        # Project documentation
```

## Try a two-row dataset

Save this sample as `readings.csv`, then select **Upload a CSV**.

```csv
sensor,temperature_c
A,26
B,29
```

The preview should show two rows and two columns. The line and bar charts use fresh random values on reruns, independently of the uploaded file.

Enter a name and click **Greet**, then toggle **Show Details**. The view selector displays placeholder messages. The login form demonstrates form submission only. Use dummy values because it does not authenticate users.
