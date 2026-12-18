# Grammar Correction with T5

Fine-tuned **T5-small** model that corrects grammatical errors in English text
and **explains the type of error**, with a Streamlit web app for interactive use.

> **Live demo:** TODO (link to Hugging Face Space or screenshot/GIF)

![App screenshot](docs/screenshot.png)

## What it does

Input: a paragraph with grammar mistakes
Output, for each sentence:
- the corrected sentence (with the mistakes underlined in the original)
- the error category (e.g. *Subject-Verb Agreement*, *Verb Tense Errors*)
- a full corrected paragraph you can copy

Example:

| Input | Output | Error type |
|---|---|---|
| He are so strong. | He is so strong. | Subject-Verb Agreement |

## How it works

T5 is a text-to-text model, so the task is framed as text generation:

```
input : fix grammar and explain: He are so strong.
target: He is so strong. ||| Subject-Verb Agreement
```

The model learns to output the corrected sentence, a `|||` separator, and the
error type. At inference time the output is split on `|||`.

- **Base model:** `t5-small` (about 60M parameters)
- **Data:** ~2,000 sentence pairs with error-type labels (`data/Grammar Correction.csv`), https://www.kaggle.com/datasets/satishgunjal/grammar-correction
  90/10 train/validation split.
- **Training:** Hugging Face `Trainer`, 10 epochs, learning rate 5e-4, batch size 16
- **Decoding:** beam search (5 beams, no-repeat n-gram size 2)

## Results

TODO: fill in after running the evaluation on the validation set.

| Model | Exact match | BLEU | Error-type accuracy |
|---|---|---|---|
| Baseline (copy input unchanged) | TODO | TODO | n/a |
| T5-small (fine-tuned) | TODO | TODO | TODO |

**Error analysis:** TODO (e.g. which categories are confused, such as
Gerund/Participle vs. Verb Tense).

## Limitations

- Small training set, so the model works best on sentence patterns similar to the data.
- Some error categories overlap, which makes the error-type label noisy.
- Sentences are corrected independently, so cross-sentence context is not used.

## Project structure

```
.
├── app.py                          # Streamlit app
├── grammar_correction_model.ipynb  # data prep, training, evaluation
├── data/                           # training data
├── requirements.txt
└── README.md
```

Trained model weights are hosted on the Hugging Face Hub: TODO (link).

## Run locally

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
python -m venv .venv
.venv\Scripts\activate          # Windows (use: source .venv/bin/activate on Mac/Linux)
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501. The first run downloads the model.

## Retrain

Open `grammar_correction_model.ipynb` and run all cells. A GPU
(e.g. Google Colab) is recommended; CPU training is slow.

## Future work

- Larger model (`flan-t5-base`) and more training data
- Separate classifier for error type, taking (incorrect, corrected) as input
- Evaluate with GLEU / ERRANT on standard benchmarks

## Tech stack

Python, PyTorch, Hugging Face Transformers, Datasets, Streamlit, scikit-learn