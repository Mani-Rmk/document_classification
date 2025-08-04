#from transformers import pipeline
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
PROMPT_FILE = "/home/bharathi/Documents/vitetech/document_classifier/utils/prompt.txt"
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

def build_prompt(text):
    with open(PROMPT_FILE, "r") as file:
        template = file.read()
    return template.replace("{your document here}",text)


def file_classification(text):
    
    prompt=build_prompt(text)
    response = model.generate_content(prompt, generation_config={
        "temperature": 0.2,
        "max_output_tokens": 1200
    })
    return response.text.strip()


# classifier = pipeline("zero-shot-classification", model="distilbert-base-uncased")
# def file_classification(text):
#     labels = ["Resume", "Invoice", "Contract", "Medical Report"]
#     result = classifier(text, candidate_labels=labels,hypothesis_template="This document is a {}.")
#     predicted = result["labels"][0]
    
#     return predicted

