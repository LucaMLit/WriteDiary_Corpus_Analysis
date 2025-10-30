import pandas as pd
import os
os.chdir(r"the path") # add here the path where you saved the project files

from tqdm import tqdm
from textblob import TextBlob
from langdetect import detect_langs

from gensim import corpora
from gensim.models import LdaModel
from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('punkt_tab')
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import re
from transformers import pipeline
from tqdm import tqdm
import torch

tqdm.pandas(desc="Processing sentiment")  # process bar
df = pd.read_csv("processed_chatgpt-tagebuch.csv",sep=";", encoding="utf-8-sig") # if you changed the name of the file in preprocessing (tagebuch korpusanalyse create csv) change it here as well

# Analysefunktionen definieren
def detect_languages(text):
    try:
        langs = detect_langs(text)
        return ', '.join([str(lang) for lang in langs])   
    except: 
        return "Error" 

lang_map = {
    'en': 'english', 'de': 'german', 'fr': 'french', 'es': 'spanish', 'it': 'italian',
    'nl': 'dutch', 'sv': 'swedish', 'no': 'norwegian', 'da': 'danish', 'fi': 'finnish',
    'pt': 'portuguese', 'ru': 'russian', 'ro': 'romanian', 'hu': 'hungarian', 'ar': 'arabic',
    'tr': 'turkish', 'id': 'indonesian'
}

def extract_language_code(language_column):
    if isinstance(language_column, str):  # Prüft, ob es überhaupt ein String ist
        match = re.match(r"([a-zA-Z]{2}):", language_column)
        if match:
            return match.group(1)  # Gibt nur den Sprachcode zurück (z.B. "de")
    return "unknown"

def get_stopwords(language_code):
    languagename = lang_map[language_code]
    try:
        if languagename in stopwords.fileids():
            stop_words = set(stopwords.words(languagename))
            if languagename == "german":
                stop_words.discard("will") 
            return stop_words
    except:
        return set()
    
lemmatizer=WordNetLemmatizer()
def preprocess_text(row):
    try:
        language_code = row['language_code']
        stop_words = get_stopwords(language_code)

        tokens = word_tokenize(row['text'].lower())
        tokens = [lemmatizer.lemmatize(word) for word in tokens if word.isalpha() and word not in stop_words]

        return " ".join(tokens)
    except:
        return "Error while preprocessing"

sentiment_pipeline = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment", device=0 if torch.cuda.is_available() else -1)

def sentiment_multilingual(text):
    try:
        result = sentiment_pipeline(text)[0]
        label = result['label']
        score = result['score']
        return label, score
    except:
        return 'neutral',0.0


# analysen durchführen und in Spalten des dataframes speichern
if 'language' not in df.columns:
    df['language'] = df['text'].progress_apply(lambda x: detect_languages(x))
#if 'sentiment_polarity' not in df.columns:
df[['sentiment_label', 'sentiment_score']] = df['text'].progress_apply(lambda x: pd.Series(sentiment_multilingual(x)))
#if 'sentiment_subjectivity' not in df.columns:
#    df['sentiment_subjectivity'] = df['text'].progress_apply(lambda x: TextBlob(x).sentiment.subjectivity)

df['language_code'] = df['language'].progress_apply(extract_language_code)

#if df['preprocessed_text'] not in df.columns:
df['preprocessed_text'] = df.progress_apply(preprocess_text, axis=1)

print(df.head())

df.to_csv("processed_chatgpttagebuch_with_sentiment.csv", index=False)