from utils.ai import analyze_report

sample_text = """
Patient Name: John Doe

Age: 45

Blood Pressure: 150/95

Glucose: 240 mg/dL

Diagnosis:
Type 2 Diabetes

Recommendation:
Lifestyle modification and medication.
"""

response = analyze_report(sample_text)

print(response)