from docx import Document
topic=input("Enter the topic")
name=input("enter your name")
college=input("Enter your college name")

doc=Document()
doc.add_heading("AI LEARNING",1)
doc.add_paragraph("Student name" + name)
doc.add_paragraph("College" + college)

doc.add_heading("INTRODUCION",1)
doc.add_paragraph("This project is about "  + topic  )

doc.add_heading("ABSTRACT",1)
doc.add_paragraph("the abstract" + topic + "." )
doc.save("docu.docx")
