import math
from pathlib import Path

def normalize_text(doc_str):
    doc_list = []
    for doc_chr in doc_str.lower():
        if doc_chr.isalnum() or doc_chr.isspace():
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

def column_to_word(vocabulary):
    column_to_word = {}
    for word, column in vocabulary.items():
        column_to_word[column] = word
    return column_to_word

def n_highest_matrix_in_m_list_documents(tf_idf_matrix, top_n, rows_m_arr, words_by_column):
    n_highest_matrix_in_m_list = []
    for mth_row_index in rows_m_arr:
        cur_row = tf_idf_matrix[mth_row_index]
        nth_highest_cur_row_sorted = sorted(cur_row, reverse=True)[:top_n]
        ith_nth_column_index_set = set()
        ith_nth_column_index_arr = []
        for ith_nth_num in nth_highest_cur_row_sorted:
            for cur_num_i in range(len(cur_row)):
                if cur_row[cur_num_i] == ith_nth_num and cur_num_i not in ith_nth_column_index_set:
                    ith_nth_column_index_set.add(cur_num_i)
                    ith_nth_column_index_arr.append(cur_num_i)
        ith_nth_column_term_arr = []

        for column_index in ith_nth_column_index_arr[:top_n]:
            ith_nth_column_term_arr.append(words_by_column[column_index])
        cur_row_of_dicts = []
        for j in range(len(ith_nth_column_term_arr)):
            cur_row_of_dicts.append({ith_nth_column_term_arr[j]: nth_highest_cur_row_sorted[j]})
        n_highest_matrix_in_m_list.append(cur_row_of_dicts)
    return n_highest_matrix_in_m_list

def method_calls(print_bool):
    documents = read_files(Path(__file__).resolve().parent / "txt_md_files_folder")

    vocabulary, vocab_size = vocabulary_dict(documents)
    words_by_column = column_to_word(vocabulary)
    tf_idf_matrix = tf_idf_matrix_maker(vocabulary, vocab_size, documents)
    if print_bool:
        for doc in documents:
            new_doc = normalize_text(doc["text"])
            print(f"File Name: {doc['filename']}")
            print(f"Character Count: {len(new_doc)}")
            print(f"First 100 Characters: {new_doc[:100]}\n")
        print(f"Number of Documents: {len(documents)}\n")

        print(f"TF-IDF: {tf_idf(tf('the', documents[3]['text']), idf('the', documents))}\n")

        print(f"Matrix dimensions: {len(tf_idf_matrix)} x {vocab_size}\n")

    n = 3
    m = [1, 3, 19]
    n_highest_matrix_in_m_list = n_highest_matrix_in_m_list_documents(tf_idf_matrix, n, m, words_by_column)
    if print_bool:
        for i in range(len(m)):
            print(f"Top {n} Highest TF-IDF Weights in Document {documents[m[i]]['filename']}: {n_highest_matrix_in_m_list[i]}")
    return tf_idf_matrix, words_by_column, documents
