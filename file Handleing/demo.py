"""
#how to read a JSON file
import csv
import json
with open("data.json","r") as read_file:
    data_value =json.load(read_file)
    print(data_value)

#how to read a word document
#pip install python-docx
import docx
if __name__ == "__main__":
    word_document = "data.docx"
    content = docx.Document(word_document)
    paragraphs = content.paragraphs

    for i in paragraphs:
        print(i.text)

"""
#how to read a csv file in python
import csv
with open("data9.csv","r") as csvfile:
    csvreader = csv.reader(csvfile)
    for row in csvreader:
        print(row)
