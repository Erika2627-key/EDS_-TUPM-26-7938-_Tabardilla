# AIP-04: Token Generation Decay

## Project Overview
This project is a Flask-based research web application for analyzing AI model performance metrics using the `llm-speed-runs-2026-11-06.csv` dataset.

The application provides user registration, authentication, a research dashboard, dataset previews, statistical analysis, visualizations, and interactive animations.

**Important Research Limitation:** The dataset contains aggregate performance metrics such as decode throughput, prefill throughput, and time to first token. It does not contain individual token timestamps or token-position latency measurements. Therefore, the current analysis cannot directly establish token-by-token generation decay.

## Technologies Used
- Python
- Flask
- Flask-WTF
- Flask-SQLAlchemy
- Flask-Login
- SQLite
- Pandas
- NumPy
- Matplotlib
- Plotly

## Project Structure
```text
AIP04_Token_Generation_Decay/
│
├── app.py
├── forms.py
├── models.py
├── clean_dataset.py
├── analysis.py
├── visualizations.py
├── animations.py
├── requirements.txt
│
├── data/
│   ├── llm-speed-runs-2026-11-06.csv
│   └── cleaned_dataset.csv
│
├── results/
│   ├── overall_statistics.csv
│   ├── workload_comparison.csv
│   ├── hardware_comparison.csv
│   └── animations/
│
├── graphs/
├── templates/
└── static/
    ├── css/
    ├── images/
    └── animations/
```

## Installation

1. Install Python.
2. Open PowerShell in the project folder.
3. Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

## Running the Data Pipeline

Run the following commands in order:

```bash
py clean_dataset.py
py analysis.py
py visualizations.py
py animations.py
```

These scripts prepare the dataset, calculate statistical results, generate graphs, and create interactive animations.

## Running the Flask Application

Start the web application:

```bash
py app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

Register a new account through the registration page before accessing protected pages.

## Main Features
- User registration and login
- Password hashing
- Protected dashboard and profile pages
- Dataset preview
- Data cleaning summary
- Statistical analysis
- Three static visualizations
- Two interactive animations
- Methodology and research limitation page
- Logout and session protection

## Security Notes
- The application uses Flask-Login for session management.
- Flask-WTF provides form validation and CSRF protection.
- Passwords are stored as password hashes.
- Configure a private `SECRET_KEY` through an environment variable before deployment.

## Research Limitation
The available dataset contains aggregate performance measurements rather than per-token generation traces. The results should be interpreted as AI inference performance comparisons, not direct measurements of token-by-token decay.

## Activity 10 Foundation
This project extends the previous Flask web application activity by retaining its authentication, database, forms, templates, and profile functionality while adding the research dashboard and data-analysis pipeline.