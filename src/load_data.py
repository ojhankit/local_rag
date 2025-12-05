import os
from dotenv import load_dotenv


# load env vars
load_dotenv()

def load_text_files():
    folder = os.getenv("DATA_FOLDER")
    if not folder:
        raise ValueError("DATA_FOLDER not set in .env")
    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Folder not found: {folder}")

    documents = []
    for file_name in os.listdir(folder):
        if file_name.endswith(".txt"):
            with open(os.path.join(folder, file_name), "r", encoding='utf-8') as f:
                documents.append(f.read())
    return documents

