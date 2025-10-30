import nltk
import re
import os
import csv
from tqdm import tqdm
os.chdir(r"add here the folder in which you saved all the files")



with open("tagebuch-chatgpt-generiert.txt", "r", encoding="utf-8-sig") as korpus:   # add here the link to the unprocessed textual data
    total_lines = sum(1 for line in korpus)
    korpus.seek(0)
    korpusliste = [] # create a list to save the file in
    current_entry = {"date": "", "title": "", "text": ""}
    now_reading_title = False

    for line in tqdm(korpus, total=total_lines, desc="Processing entries"):
        line = line.strip()
        if line and not line.endswith((" ", ".", "!", "?", ":", ";")):
            line = line + " "
        if re.match("##### DATE:", line): # regex checking if line is a date
            date = re.search(r"(\d{4}-\d{2}-\d{2})", line)
            current_entry = {"date": date.group(1), "title": "", "text": ""}
            now_reading_title = True
            continue
        if now_reading_title:
            if re.match("----------------------------------------", line):
                if current_entry["title"]=="": 
                    current_entry["title"] = "No Title"
                now_reading_title = False
            else: current_entry["title"] += " " +line
        
        elif re.match("##### END #######################", line):
            korpusliste.append(current_entry)
            current_entry = {"date": "", "title": "", "text": ""}     
        elif not now_reading_title:
            current_entry["text"] +=line

#print(str(korpusliste))

with open("processed_chatgpt-tagebuch.csv", "w", newline='', encoding="utf-8") as csv_file: # it is not recommended to change the filename as the other analyses use the preprocessed data from this file
    fieldnames = ["date", "title", "text"]  # The header row
    writer = csv.DictWriter(csv_file, fieldnames=fieldnames, delimiter=";")

    writer.writeheader()  # Write the header row
    for entry in korpusliste:
        writer.writerow(entry)  # Write each dictionary as a row
korpus.close()
