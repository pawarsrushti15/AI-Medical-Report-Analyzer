from utils.ocr import extract_text

file_path = file_path = "C:/Users/pawar/AI-medical-image-analyzer/sample_report.jpg"  # Change this to your own file

text = extract_text(file_path)

print("Extracted Text:\n")
print(text)