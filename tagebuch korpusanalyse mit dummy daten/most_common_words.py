from collections import Counter
import pandas as pd
import os
os.chdir(r"C:\Users\borus\OneDrive\Dokumente\Studium\Spaß\NLP lernen Projekte\tagebuch korpusanalyse mit dummy daten")
from nltk.util import ngrams

df = pd.read_csv("processed_chatgpt-tagebuch.csv", sep=";", encoding="utf-8-sig") # do not change this filename if you want the other analyses to work

word_freq = Counter()
bigram_freq = Counter()
trigram_freq = Counter()

# Alle Tokens aus allen Zeilen zusammenführen
for text in df['preprocessed_text']:
    words = text.split()
    word_freq.update(words)

    bigrams = ngrams(words, 2)
    trigrams = ngrams(words, 3)

    bigram_freq.update(bigrams)
    trigram_freq.update(trigrams)

#all_tokens = [word for tokens in df['preprocessed_text'] for word in tokens]

# Häufigste Wörter zählen

most_common_words = word_freq.most_common(40)  # Top 20 häufigste Wörter
most_common_bigrams = bigram_freq.most_common(30) #Top 20 häufigste Zweiwortkombis
most_common_trigrams = trigram_freq.most_common(30) # Top 20 häufigste Dreiwortkombis

print("Häufigste Wörter")
print(most_common_words)

print("-------------------")
print("Häufigste Bigramme")
print(most_common_bigrams)

print("-------------------")
print("Häufigste Trigramme")
print(most_common_trigrams)

print("    ")
print("--------------------------")
print("Wortzählen")
word_counter = Counter()
for text in df['preprocessed_text']:
    words = text.split()  # Tokenisierung durch Split
    word_counter.update(words)
    
# Wort, für das Analysen gemacht werden sollen - immer kleinschreiben
search_word = "handy"
word_count = word_counter[search_word]
print(f"Das Wort '{search_word}' kommt {word_count} mal vor.")

bigrams_with_word = {}
for bigram, count in bigram_freq.items():
    if search_word in bigram:
        bigrams_with_word[bigram] = count

trigrams_with_word = {}
for trigram, count in trigram_freq.items():
    if search_word in trigram:
        trigrams_with_word[trigram] = count

bigrams_sorted = sorted(bigrams_with_word.items(), key=lambda x: x[1], reverse=True)
trigrams_sorted = sorted(trigrams_with_word.items(), key=lambda x: x[1], reverse=True)

print("Häufigste Bigramme")
for bigram, count in bigrams_sorted[:10]:
    print(f"{bigram}:{count} mal")
print("Häufigste Trigramme")
for trigram, count in trigrams_sorted[:10]:
    print(f"{trigram}: {count} mal")
