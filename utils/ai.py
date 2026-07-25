import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_report(report_text):
    prompt = f"""
You are an experienced medical assistant.

Analyze the following OCR-extracted medical report.

Provide your response in the following format:

## Summary
...

## Explanation
...

## Important Findings
...

## Questions to Ask Your Doctor
...

## Disclaimer
This analysis is AI-generated and should not replace professional medical advice.

Medical Report:
{report_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=800,
    )

    return response.choices[0].message.content