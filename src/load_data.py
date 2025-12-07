import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def load_txt_files():
    """
    Load all .txt files from the folder specified in DATA_FOLDER env variable
    Returns a list of document texts
    """
    folder = os.getenv("DATA_FOLDER")
    if not folder:
        raise ValueError("DATA_FOLDER not set in .env")
    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Folder not found: {folder}")

    documents = []
    for file_name in os.listdir(folder):
        if file_name.endswith(".txt"):
            file_path = os.path.join(folder, file_name)
            with open(file_path, "r", encoding='utf-8') as f:
                documents.append(f.read())
    
    return documents