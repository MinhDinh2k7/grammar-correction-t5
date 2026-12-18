<<<<<<< HEAD
import os
os.environ["STREAMLIT_FILE_WATCHER_TYPE"] = "none"

import streamlit as st
st.set_page_config(layout="wide")

from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch
import re
import difflib

# Load model and tokenizer
@st.cache_resource
def load_model():
    tokenizer = T5Tokenizer.from_pretrained("results/checkpoint-1140")
    model = T5ForConditionalGeneration.from_pretrained("results/checkpoint-1140")
    device = torch.device("cpu")
    model = model.to(device)
    return tokenizer, model, device

tokenizer, model, device = load_model()

# Sentence splitter using regex
def split_into_sentences(text):
    sentence_endings = re.compile(r'(?<=[.!?])\s+(?=[A-Z])')
    sentences = sentence_endings.split(text.strip())
    return [s.strip() for s in sentences if s.strip()]

# Highlight differences with red underlines
def highlight_differences(original, corrected):
    original_words = original.split()
    corrected_words = corrected.split()

    diff = difflib.ndiff(original_words, corrected_words)
    highlighted = []

    for token in diff:
        if token.startswith("- "):  # Word was removed (i.e., incorrect)
            word = token[2:]
            highlighted.append(f"<u style='color: red; text-decoration-color: red; text-decoration-thickness: 2px;'>{word}</u>")
        elif token.startswith("  "):  # Word is unchanged
            highlighted.append(token[2:])

    return " ".join(highlighted)

# Grammar correction function
def correct_paragraph(paragraph):
    sentences = split_into_sentences(paragraph)
    corrected_sentences = []
    explanations = []

    for sentence in sentences:
        input_text = "fix grammar and explain: " + sentence
        input_ids = tokenizer.encode(input_text, return_tensors="pt", truncation=True, max_length=512).to(device)

        output_ids = model.generate(
            input_ids,
            max_length=64,
            num_beams=5,
            early_stopping=True,
            no_repeat_ngram_size=2
        )

        output_text_clean = tokenizer.decode(output_ids[0], skip_special_tokens=True, clean_up_tokenization_spaces=True).strip()

        if "|||" in output_text_clean:
            corrected, reason = map(str.strip, output_text_clean.split("|||", 1))
        else:
            corrected, reason = output_text_clean, "No explanation provided."

        corrected_sentences.append(corrected)
        explanations.append(reason)

    full_corrected_paragraph = " ".join(corrected_sentences)
    return sentences, corrected_sentences, explanations, full_corrected_paragraph

# === Streamlit UI Layout ===
st.title("📝 Grammar Correction App")
st.write("Enter a paragraph with grammar mistakes. It will correct and explain each sentence.")

spacer1, input_col, spacer2, output_col, spacer3 = st.columns([0.05, 0.5, 0.05, 0.3, 0.1])

with input_col:
    user_input = st.text_area("✍️ Input your paragraph:", height=200, key="input_text")

with output_col:
    if st.button("✅ Correct Grammar"):
        if user_input.strip() == "":
            st.warning("⚠️ Please enter some text.")
        else:
            original_sentences, corrected_list, reason_list, full_paragraph = correct_paragraph(user_input)

            st.markdown("#### ✅ Corrected Output:")
            for i, (orig, corrected, reason) in enumerate(zip(original_sentences, corrected_list, reason_list), 1):
                highlighted = highlight_differences(orig, corrected)

                st.markdown(
                    f"""
                    <div style='margin-bottom: 1rem;'>
                        <div style='font-size: 120%; background-color: #330000; padding: 0.4rem; border-radius: 0.5rem; color: #ffcccc;'>
                            <b>Incorrect:</b> {highlighted}
                        </div>
                        <div style='font-size: 130%; background-color: #003300; padding: 0.5rem; border-radius: 0.5rem; color: lightgreen;'>
                            <b>Corrected:</b> {corrected}
                        </div>
                        <div style='font-size: 70%; color: #bbb;'>🧐 <b>Explanation {i}:</b> {reason}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

if 'full_paragraph' in locals():
    with input_col:
        st.markdown("#### 📋 Full Corrected Paragraph:")
        st.text_area(
            label="You can copy this:",
            value=full_paragraph,
            height=200,
            key="combined_paragraph_output"
=======
import os
os.environ["STREAMLIT_FILE_WATCHER_TYPE"] = "none"

import streamlit as st
st.set_page_config(layout="wide")

from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch
import re
import difflib

# Load model and tokenizer
@st.cache_resource
def load_model():
    tokenizer = T5Tokenizer.from_pretrained("results/checkpoint-1140")
    model = T5ForConditionalGeneration.from_pretrained("results/checkpoint-1140")
    device = torch.device("cpu")
    model = model.to(device)
    return tokenizer, model, device

tokenizer, model, device = load_model()

# Sentence splitter using regex
def split_into_sentences(text):
    sentence_endings = re.compile(r'(?<=[.!?])\s+(?=[A-Z])')
    sentences = sentence_endings.split(text.strip())
    return [s.strip() for s in sentences if s.strip()]

# Highlight differences with red underlines
def highlight_differences(original, corrected):
    original_words = original.split()
    corrected_words = corrected.split()

    diff = difflib.ndiff(original_words, corrected_words)
    highlighted = []

    for token in diff:
        if token.startswith("- "):  # Word was removed (i.e., incorrect)
            word = token[2:]
            highlighted.append(f"<u style='color: red; text-decoration-color: red; text-decoration-thickness: 2px;'>{word}</u>")
        elif token.startswith("  "):  # Word is unchanged
            highlighted.append(token[2:])

    return " ".join(highlighted)

# Grammar correction function
def correct_paragraph(paragraph):
    sentences = split_into_sentences(paragraph)
    corrected_sentences = []
    explanations = []

    for sentence in sentences:
        input_text = "fix grammar and explain: " + sentence
        input_ids = tokenizer.encode(input_text, return_tensors="pt", truncation=True, max_length=512).to(device)

        output_ids = model.generate(
            input_ids,
            max_length=64,
            num_beams=5,
            early_stopping=True,
            no_repeat_ngram_size=2
        )

        output_text_clean = tokenizer.decode(output_ids[0], skip_special_tokens=True, clean_up_tokenization_spaces=True).strip()

        if "|||" in output_text_clean:
            corrected, reason = map(str.strip, output_text_clean.split("|||", 1))
        else:
            corrected, reason = output_text_clean, "No explanation provided."

        corrected_sentences.append(corrected)
        explanations.append(reason)

    full_corrected_paragraph = " ".join(corrected_sentences)
    return sentences, corrected_sentences, explanations, full_corrected_paragraph

# === Streamlit UI Layout ===
st.title("📝 Grammar Correction App")
st.write("Enter a paragraph with grammar mistakes. It will correct and explain each sentence.")

spacer1, input_col, spacer2, output_col, spacer3 = st.columns([0.05, 0.5, 0.05, 0.3, 0.1])

with input_col:
    user_input = st.text_area("✍️ Input your paragraph:", height=200, key="input_text")

with output_col:
    if st.button("✅ Correct Grammar"):
        if user_input.strip() == "":
            st.warning("⚠️ Please enter some text.")
        else:
            original_sentences, corrected_list, reason_list, full_paragraph = correct_paragraph(user_input)

            st.markdown("#### ✅ Corrected Output:")
            for i, (orig, corrected, reason) in enumerate(zip(original_sentences, corrected_list, reason_list), 1):
                highlighted = highlight_differences(orig, corrected)

                st.markdown(
                    f"""
                    <div style='margin-bottom: 1rem;'>
                        <div style='font-size: 120%; background-color: #330000; padding: 0.4rem; border-radius: 0.5rem; color: #ffcccc;'>
                            <b>Incorrect:</b> {highlighted}
                        </div>
                        <div style='font-size: 130%; background-color: #003300; padding: 0.5rem; border-radius: 0.5rem; color: lightgreen;'>
                            <b>Corrected:</b> {corrected}
                        </div>
                        <div style='font-size: 70%; color: #bbb;'>🧐 <b>Explanation {i}:</b> {reason}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

if 'full_paragraph' in locals():
    with input_col:
        st.markdown("#### 📋 Full Corrected Paragraph:")
        st.text_area(
            label="You can copy this:",
            value=full_paragraph,
            height=200,
            key="combined_paragraph_output"
>>>>>>> 1284bfdc32b03f7f842ec2f86747d7a719e6312a
        )