# Sentiment Analysis App

A simple Python sentiment analysis app for Arabic and English text.
The app detects language, preprocesses the input, and classifies sentiment using pre-trained models.

## Features

- Automatic language detection for Arabic and English
- Separate preprocessing pipelines for each language
- Sentence-level sentiment prediction
- Console-based interactive mode

## Project Structure

- `src/main.py` - Entry point for the application
- `src/classifier.py` - Arabic and English sentiment classifier wrappers
- `src/config.py` - Environment-backed model configuration
- `src/language_detector.py` - Language detection using `lingua`
- `src/pipeline.py` - Validation, detection, preprocessing, and classification pipeline
- `src/preprocessor.py` - Text preprocessing for Arabic and English
- `src/validator.py` - Input validation
- `src/.env.example` - Example environment variables for model paths

## Requirements

- Python 3.8+
- `joblib`
- `lingua`
- `nltk`
- `python-dotenv`

## Setup

1. Create a virtual environment and activate it:

```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r src/requirements.txt
```

3. Download required NLTK data:

```bash
python -m nltk.downloader punkt wordnet stopwords averaged_perceptron_tagger
```

4. Create a `.env` file in the `src/` folder based on `.env.example` and set your model paths:

```dotenv
ENGLISH_XGB_MODEL_PATH=/path/to/english_model.joblib
ENGLISH_XGB_VECTORIZER_PATH=/path/to/english_vectorizer.joblib
ARABIC_NB_MODEL_PATH=/path/to/arabic_model.joblib
ARABIC_NB_VECTORIZER_PATH=/path/to/arabic_vectorizer.joblib
```

## Usage

Run the app from the `src/` folder:

```bash
cd src
python main.py
```

Type a sentence and press Enter. Type `exit` to quit.

## Notes

- The validator requires at least 2 words and at least one Arabic or English letter.
- Arabic preprocessing removes diacritics and stop words, then stems tokens.
- English preprocessing tokenizes, lemmatizes, and removes stop words while preserving negation words.

