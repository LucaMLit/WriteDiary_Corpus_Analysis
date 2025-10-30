# WriteDiary_Corpus_Analysis

Practicing NLP and Sentiment Analysis in Python
I did this private "for fun" project at first using personal data exported from the WriteDiary app but I have created some dummy data with ChatGPT here for demonstration. 

If you want to analyze your own data, export the txt file from WriteDiary App, save all the python files and your txt file in the same folder. 
Enter the folder path in the beginning of the python files. 
Enter the name of your txt file in the python file "tagebuch korpusanalyse create csv".py
Then run the python files in the following order.

# Order of running
Before running, enter the name of your txt file in the python file "tagebuch korpusanalyse create csv".py (there is a comment indicating where to do this)
1. Run the file tagebuch korpusanalyse create csv.py (preprocessing, tokenization, removing stopwords by language)
2. Run most common words.py (First basic analyses - most common words, most common bi- and trigrams)
3. Run analyse.py (language detection, sentiment analsys)

Results can be viewed in the processed_chatgpttagebuch_with_sentiment.csv (of course you can choose a custom filename as well).

Maybe I will simplify everything someday to make it easier to use custom filenames. 
