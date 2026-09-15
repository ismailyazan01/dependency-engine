import math
from pathlib import Path

def tf(t, doc):
    docList = []
    for chr in doc.lower():
        if ord(chr) == 10 or ord(chr) == 32 or (48 <= ord(chr) <= 57) or (97 <= ord(chr) <= 122):
            docList.append(chr)
        else:
            docList.append(' ')
    docStr = "".join(docList)
    if len(docStr.split()) == 0:
        raise ValueError("Document cannot be empty")
    else:
        return docStr.lower().split().count(t.lower()) / len(docStr.split())

def idf(t, documents):
    numOfDocs = len(documents)
    tNumInDocs = 0
    for doc in documents:
        docList = []
        for chr in doc["text"].lower():
            if ord(chr) == 10 or ord(chr) == 32 or (48 <= ord(chr) <= 57) or (97 <= ord(chr) <= 122):
                docList.append(chr)
            else:
                docList.append(' ')
        docStr = "".join(docList)
        if t.lower() in docStr.lower().split():
            tNumInDocs += 1
    if tNumInDocs == 0:
        raise ValueError("Term not found in the collection")
    else:
        return math.log(numOfDocs / tNumInDocs)

def tf_idf(tf_val, idf_val):
    return tf_val * idf_val

def readFiles():
    dir_path = Path("/Users/yazanismail/Documents/ChatGPT/dependence_engine/SubProjects/01_tf_idf_file_loader/txt_md_files_folder")
    documents = []

    for file_path in sorted(dir_path.iterdir()):
        if file_path.is_file() and (file_path.suffix == ".md" or file_path.suffix == ".txt"):
            fileName = file_path.name
            fileType = file_path.suffix

            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()
            documents.append({"filename": fileName, "text": content, "filetype": fileType})
    return documents

documents = readFiles()

for doc in documents:
    print(f"File Name: {doc['filename']}")
    print(f"Character Count: {len(doc['text']) - len(doc['text'].split())}")
    print(f"Documents First 100 Characters: {doc['text'][:100]}\n")
print(f"Number of Documents: {len(documents)}\n")

print(f"TF-IDF: {tf_idf(tf('the', documents[3]['text']), idf('the', documents))}\n")
