import os
from dotenv import load_dotenv

load_dotenv()

DATA_BASE_PATH = os.getenv("DATA_BASE_PATH")
TRAIN_CSV = os.path.join(DATA_BASE_PATH, "train.csv")
AUDIO_DIR = os.path.join(DATA_BASE_PATH, "train_audio")