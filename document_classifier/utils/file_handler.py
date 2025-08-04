import uuid
from pathlib import Path

def save_uploaded_file(uploaded_file, save_dir="uploads"):
    Path(save_dir).mkdir(parents=True, exist_ok=True)
    file_ext = Path(uploaded_file.name).suffix
    unique_name = f"{uuid.uuid4()}{file_ext}"
    save_path = Path(save_dir) / unique_name

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    return save_path
