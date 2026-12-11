# AI-Powered Multiple Disease Prediction System

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikitlearn&logoColor=white)

## Project Overview

A machine learning-based healthcare application that predicts
the likelihood of multiple diseases using user-provided
health parameters.

## Features

- Diabetes prediction
- Heart disease prediction
- Parkinson's disease prediction
- Interactive Streamlit dashboard
- Integrated Gemini AI chatbot
- Pre-trained machine learning models
- Jupyter notebooks for model development

## Technology Stack

- Python
- Scikit-learn
- NumPy
- Streamlit
- Google Gemini API
- Jupyter Notebook

## Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/samarth2524-dot/AI-Multiple-Disease-Prediction.git
cd AI-Multiple-Disease-Prediction
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run the Prediction Application

```powershell
cd "AI\ML Web App"
python -m streamlit run "multiple disease pred.py"
```

## Run the Chatbot-Enabled Application

From the repository root, configure your own Gemini API key:

```powershell
$env:GEMINI_API_KEY = "YOUR_API_KEY"
cd "AI\Multiple Disease Prediction System"
python -m streamlit run "multiple disease pred.py"
```

## Project Structure

- AI/Diabetes - Diabetes model development
- AI/Heart Disease - Heart disease model development
- AI/Parkinson's Disease - Parkinson's model development
- AI/ML Web App - Streamlit prediction application
- AI/Multiple Disease Prediction System - Chatbot integration

## Security

API credentials are managed through environment variables.
No API keys should be committed to the repository.

## Disclaimer

This project is intended for educational and research purposes.
Its predictions are not clinically validated and must not
replace professional medical diagnosis.

