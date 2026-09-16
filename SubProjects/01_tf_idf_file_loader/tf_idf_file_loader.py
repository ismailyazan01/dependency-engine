import math
from pathlib import Path

def normalize_text(doc_str):
    doc_list = []
    for doc_chr in doc_str.lower():
        if ord(doc_chr) == 10 or ord(doc_chr) == 32 or (48 <= ord(doc_chr) <= 57) or (97 <= ord(doc_chr) <= 122):
            doc_list.append(doc_chr)
        else:
            doc_list.append(' ')
    return "".join(doc_list)

def tf(t, doc_str):
    new_doc = normalize_text(doc_str)
    new_doc_arr = new_doc.split()
    if len(new_doc_arr) == 0:
        raise ValueError("Document cannot be empty")
    return new_doc_arr.count(t.lower()) / len(new_doc_arr)

def idf(t, documents):
    if len(documents) == 0:
        raise ValueError("Collection of documents cannot be empty")
    num_of_docs = len(documents)
    t_num_in_docs = 0
    for doc in documents:
        new_doc = normalize_text(doc["text"])
        if t.lower() in new_doc.split():
            t_num_in_docs += 1
    if t_num_in_docs == 0:
        raise ValueError("Term not found in the collection")
    else:
        return math.log(num_of_docs / t_num_in_docs)

def tf_idf(tf_val, idf_val):
    return tf_val * idf_val

def read_files(dir_path_str):
    dir_path = Path(dir_path_str)
    documents = []

    for file_path in sorted(dir_path.iterdir()):
        if file_path.is_file() and (file_path.suffix.lower() == ".md" or file_path.suffix.lower() == ".txt"):
            file_name = file_path.name
            file_type = file_path.suffix.lower()

            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()
            documents.append({"filename": file_name, "text": content, "filetype": file_type})
    return documents

def vocabulary_dict(documents):
    column_index = 0
    vocabulary = {}
    for doc in documents:
        doc_text = normalize_text(doc["text"])
        for word in doc_text.split():
            if word not in vocabulary:
                vocabulary[word] = column_index
                column_index += 1
    return vocabulary, column_index


def tf_idf_matrix_maker(vocabulary, vocab_list_length, documents):
    tf_idf_matrix = [
        [0.0] * vocab_list_length
        for _ in range(len(documents))
    ]
    for i in range(len(documents)):
        doc_text = normalize_text(documents[i]["text"])
        doc_text_arr = doc_text.split()
        for j in range(len(doc_text_arr)):
            tf_idf_matrix[i][vocabulary.get(doc_text_arr[j])] = tf_idf(tf(doc_text_arr[j], doc_text), idf(doc_text_arr[j], documents))
    return tf_idf_matrix

def n_highest_matrix_in_m_list_documents(tf_idf_matrix, n, m):
    n_highest_matrix_in_m_list = []
    for i in range(len(m)):
        mth_arr = tf_idf_matrix[m[i]].sorted()[:n]
        n_highest_matrix_in_m_list.append({m[i]: mth_arr})
    return n_highest_matrix_in_m_list

documents = read_files("/Users/yazanismail/Documents/ChatGPT/dependence_engine/SubProjects/01_tf_idf_file_loader/txt_md_files_folder")

vocabulary, vocab_size = vocabulary_dict(documents)
tf_idf_matrix = tf_idf_matrix_maker(vocabulary, vocab_size, documents)

for doc in documents:
    new_doc = normalize_text(doc["text"])
    print(f"File Name: {doc['filename']}")
    print(f"Character Count: {len(new_doc)}")
    print(f"First 100 Characters: {new_doc[:100]}\n")
print(f"Number of Documents: {len(documents)}\n")

print(f"TF-IDF: {tf_idf(tf('the', documents[3]['text']), idf('the', documents))}\n")

print(f"Matrix dimensions: {len(tf_idf_matrix)} x {vocab_size}")
