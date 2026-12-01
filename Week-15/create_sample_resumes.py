
from docx import Document
from reportlab.pdfgen import canvas

# Create sample DOCX
doc = Document()
doc.add_heading("Sample Resume", level=1)
doc.add_paragraph("Name: Rahul Sharma")
doc.add_paragraph("Skills: Python, SQL, Excel, Data Analysis")
doc.add_paragraph("Experience: 2 years in data analysis")

doc.save("sample_resume.docx")

# Create sample PDF
pdf = canvas.Canvas("sample_resume.pdf")
pdf.drawString(100, 750, "Sample Resume")
pdf.drawString(100, 720, "Name: Rahul Sharma")
pdf.drawString(100, 690, "Skills: Python, SQL, Excel, Data Analysis")
pdf.drawString(100, 660, "Experience: 2 years in data analysis")
pdf.save()

print("Sample PDF and DOCX resumes created successfully!")