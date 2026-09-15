from pathlib import Path
import math

def tf(t, doc):
    if len(doc.split()) == 0:
        raise ValueError("Document cannot be empty")
    else:
        return doc.lower().split().count(t.lower()) / len(doc.split())
    
def idf(t, documents):
    numOfDocs = len(documents)
    tNumInDocs = 0
    for doc in documents:
        if t.lower() in doc["text"].lower().split():
            tNumInDocs += 1
    if tNumInDocs == 0:
        raise ValueError("Document cannot be empty")
    else:
        return math.log(numOfDocs / tNumInDocs)
    
def readFiles():
    dir_path = Path("/Users/yazanismail/Documents/ChatGPT/dependence_engine/SubProjects/01_ExplainableBaseline/txt_md_files_folder")
    documents = []

    for file_path in sorted(dir_path.iterdir()):
        if file_path.is_file() and (file_path.suffix == ".md" or file_path.suffix == ".txt"):
            fileName = file_path.name
            fileType = file_path.suffix

            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()
            documents.append({"filename": fileName, "text": content, "filetype": fileType})
    return documents

def tf_idf(tf_val, idf_val):
    return tf_val * idf_val

documents = readFiles()

for doc in documents:
    print(f"File Name: {doc['filename']}")
    print(f"Character Count: {len(doc['text']) - doc['text'].count(' ')}")
    print(f"Documents First 100 Characters: {doc['text'][:100]}")
print(f"Number of Documents: {len(documents)}")
