# BirdCLEF-2026-Pantanal

A deep learning solution for the BirdCLEF 2026 Kaggle competition, focusing on automated acoustic species identification in the Brazilian Pantanal. This project utilizes multi-label classification to detect and identify vocalizations of birds, amphibians, mammals, and reptiles within complex, real-world soundscapes.

### 🔗 Quick Links

- **Recommended Extensions** [Python Environment Manager](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-python-envs)
- **Competition:** [BirdCLEF 2026 - Brazilian Pantanal](https://www.kaggle.com/competitions/birdclef-2026)
- **Submission Notebook:** [View on Kaggle](https://www.kaggle.com/code/sudhanshuambastha/birdclef-2026-pantanal-ensemble-inference)

### 🛠️ Local Environment Setup

To ensure the notebook can access the 16GB+ dataset from your local drive (or Google Drive for Desktop), follow these steps:

1. Initialize Virtual Environment

   ```
   python -m venv venv
   ```

   ```
   .\venv\Scripts\activate
   ```

2. Install Dependencies & Update Requirements
   You can install the entire project environment in one go using the shared requirements file:

   ```
   pip install -r requirements.txt
   ```

   [!TIP]To add new libraries and update the file automatically, use our custom installer script:

   ```
   ./scripts/install.ps1 <package-name>
   ```

   ```
   pip freeze > requirements.txt
   ```

3. Setup Environment Variables (.env)
   Create a file named .env in the root directory to map your local data path:

   ```
   DATA_BASE_PATH=H:\.shortcut-targets-by-id\your-unique-id\ML_Folder
   ```

### 🛰️ Connecting VS Code to Local Kernel

To read local files and use the installed libraries, you must switch the notebook kernel:

1. Open `main.ipynb` in VS Code.
2. Click "Select Kernel" (top right corner).
3. Choose Python Environments...
4. Select the one pointing to `./venv/Scripts/python.exe`.

Note: Ensure your terminal path matches your project root using `os.getcwd()` if paths still return False.

```
BirdCLEF-2026-Pantanal/
├── .env
├── .github
├── .gitignore
├── LICENSE
├── main.ipynb
├── models
│   ├── logistic_reg.pkl
│   └── logistic_scaler.pkl
├── notebooks
│   └── logistic_regression.ipynb
├── processed_features.csv
├── README.md
├── requirements.txt
├── scripts
│   ├── bundle.py
│   └── install.ps1
├── src
│   ├── config.py
├── venv
```

### 💡 Why this setup?

- **Zero-Copy Data:** By using the H: drive (Google Drive for Desktop), we stream data without filling up local SSDs.
- **Reproducibility:** The .env system allows every teammate to have a different file structure while running the exact same code.
- **Kaggle-Ready:** The paths are designed to fail-over to Kaggle’s default /kaggle/input/ structure automatically.
