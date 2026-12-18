📝 Grammar Correction & Explanation System (T5 + Streamlit)
This project is an end-to-end grammar correction system that fixes grammatical errors and explains the error type for each sentence. It demonstrates applied Natural Language Processing, Transformer fine-tuning, and ML deployment through an interactive web application.

🚀 Features
Sentence-level grammar correction
Automatic error explanation (e.g., tense, agreement, punctuation)
Visual highlighting of incorrect words
Interactive Streamlit web interface
Fine-tuned Transformer model (not rule-based)
CPU-friendly inference

🧠 Model & Training
Base model: t5-small
Task format:
Input:  fix grammar and explain: <incorrect sentence>
Output: <correct sentence> ||| <error type>


Dataset: Kaggle Grammar Correction Dataset
https://www.kaggle.com/datasets/satishgunjal/grammar-correction
Training: Hugging Face Trainer, masked padding loss, beam search decoding

📂 Repository Structure
├── app.py                         # Streamlit application
├── grammar_correction_model.ipynb # Model training & fine-tuning
├── requirements.txt               # Dependencies
└── README.md

Dataset, trained model, and checkpoints are intentionally excluded and must be generated locally.

🛠️ Setup Instructions
Clone repository
git clone https://github.com/your-username/grammar-correction-t5.git
cd grammar-correction-t5

Install dependencies
pip install -r requirements.txt

Download dataset
Place Grammar Correction.csv in:
archive/Grammar Correction.csv

Train the model
Run grammar_correction_model.ipynb to generate model checkpoints.
Run the app
streamlit run app.py


📌 Skills Demonstrated
Transformer fine-tuning · NLP task design · Hugging Face · Streamlit · Applied ML engineering