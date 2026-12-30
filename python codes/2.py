
from docx import Document
topic=input("Enter the topic:")
print("your topic",topic)
doc= Document()
doc.add_heading(topic,0)
doc.add_paragraph("Learning VSCODE operations and agentic ai basic with help of chatGPT")
doc.save("documate.docx")
print("your document was created successfully")
