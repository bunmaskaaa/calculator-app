import os
from dotenv import load_dotenv

load_dotenv()

def get_config() -> dict:
    history_file = os.getenv("HISTORY_FILE", "history.csv")
    auto_save = os.getenv("AUTO_SAVE", "False").lower() == "true"
    return {"HISTORY_FILE": history_file, "AUTO_SAVE": auto_save}