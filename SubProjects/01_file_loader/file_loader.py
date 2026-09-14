from pathlib import Path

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

documents = readFiles()

for doc in documents:
    print(f"File Name: {doc["filename"]}")
    print(f"Character Count: {len(doc["text"]) - doc["text"].count(' ')}")
    print(f"Documents First 100 Characters: {doc["text"][:100]}")
print(f"Number of Documents: {len(documents)}")
