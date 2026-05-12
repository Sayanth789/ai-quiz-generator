import os
import json
import traceback
import pandas as pd

from dotenv import load_dotenv

from src.mcqgenerator.utils import read_file, get_table_data
from src.mcqgenerator.logger import logging

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import (
    JsonOutputParser,
    StrOutputParser
)

# Load environment variables
load_dotenv()

# Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.5
)

# =========================
# QUIZ GENERATION TEMPLATE
# =========================

TEMPLATE = """
Text:
{text}

You are an expert MCQ maker.

Given the above text, create {number} multiple choice questions on {subject}
in a {tone} tone.

Return the response in this JSON format:
{response_json}
"""

quiz_generation_prompt = PromptTemplate(
    input_variables=[
        "text",
        "number",
        "subject",
        "tone",
        "response_json"
    ],
    template=TEMPLATE
)

quiz_chain = (
    quiz_generation_prompt
    | llm
    | JsonOutputParser()
)

# =========================
# REVIEW TEMPLATE
# =========================

TEMPLATE2 = """
You are an expert English grammarian and writer.

Given a Multiple Choice Quiz for {subject},
evaluate the complexity of the questions.

If the quiz is not appropriate for the students'
cognitive and analytical abilities,
improve the questions and adjust the tone.

Quiz_MCQs:
{quiz}

Provide a detailed review.
"""

quiz_evaluation_prompt = PromptTemplate(
    input_variables=["subject", "quiz"],
    template=TEMPLATE2
)

review_chain = (
    quiz_evaluation_prompt
    | llm
    | StrOutputParser()
)