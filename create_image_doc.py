import docx
from docx import Document
from docx.shared import Inches

def create_images_doc():
    doc = Document()
    doc.add_heading('Project Images for Logbook', 0)

    # Image 1
    doc.add_heading('1. Abstract / Introduction Image', level=1)
    doc.add_paragraph('Placement: Put this generated image in CHAPTER 1: INTRODUCTION or ABSTRACT to show an overview of AI in healthcare.')
    try:
        doc.add_picture(r'C:\Users\shaik\.gemini\antigravity\brain\07bb0db8-8fa8-48b7-b899-0dd18bdfbdc3\diabetes_ai_concept_1773394506234.png', width=Inches(5))
    except Exception as e:
        doc.add_paragraph(f"Could not load image: {e}")
    doc.add_page_break()

    # Image 2
    doc.add_heading('2. System Architecture Outline', level=1)
    doc.add_paragraph('Placement: Put this image under CHAPTER 3: SYSTEM ANALYSIS. This acts as the process flowchart.')
    try:
        doc.add_picture(r'c:\Users\shaik\Desktop\End-to-End-Diabetes-Prediction-Application-Using-Machine-Learning-master\flowchart.png', width=Inches(5))
    except Exception as e:
        doc.add_paragraph(f"Could not load image: {e}")
    doc.add_page_break()

    # Image 3
    doc.add_heading('3. The Random Forest Logic', level=1)
    doc.add_paragraph('Placement: Place this generated conceptual image under CHAPTER 5: METHODOLOGY AND ALGORITHMS (under Model Training) to demonstrate the learning ensemble.')
    try:
        doc.add_picture(r'C:\Users\shaik\.gemini\antigravity\brain\07bb0db8-8fa8-48b7-b899-0dd18bdfbdc3\random_forest_diagram_1773394561803.png', width=Inches(5))
    except Exception as e:
        doc.add_paragraph(f"Could not load image: {e}")
    doc.add_page_break()

    # Image 4
    doc.add_heading('4. Web Interface Real Demo', level=1)
    doc.add_paragraph('Placement: Place this existing screenshot inside CHAPTER 8: TEST CASES AND OUTPUTS to demonstrate the actual working input/output web UI.')
    try:
        doc.add_picture(r'c:\Users\shaik\Desktop\End-to-End-Diabetes-Prediction-Application-Using-Machine-Learning-master\Image Jan 22, 2026, 07_48_38 PM.png', width=Inches(5))
    except Exception as e:
        doc.add_paragraph(f"Could not load image: {e}")
    doc.add_page_break()

    # Image 5
    doc.add_heading('5. Data Analytics Vision', level=1)
    doc.add_paragraph('Placement: Place this generated data concept inside CHAPTER 7: DATASET SAMPLE or earlier in METHODOLOGY to showcase big data in healthcare visuals.')
    try:
        doc.add_picture(r'C:\Users\shaik\.gemini\antigravity\brain\07bb0db8-8fa8-48b7-b899-0dd18bdfbdc3\data_analysis_dashboard_1773394578726.png', width=Inches(5))
    except Exception as e:
        doc.add_paragraph(f"Could not load image: {e}")
    doc.add_page_break()

    # Image 6
    doc.add_heading('6. Mobile Healthcare Concept', level=1)
    doc.add_paragraph('Placement: Place this generated mobile app concept inside CHAPTER 1: INTRODUCTION (Future Scope) or CHAPTER 3: SYSTEM ANALYSIS to show how the system could be extended to mobile devices.')
    try:
        doc.add_picture(r'C:\Users\shaik\.gemini\antigravity\brain\07bb0db8-8fa8-48b7-b899-0dd18bdfbdc3\healthcare_mobile_app_concept_1773395481695.png', width=Inches(5))
    except Exception as e:
        doc.add_paragraph(f"Could not load image: {e}")
    doc.add_page_break()

    # Image 8
    doc.add_heading('8. Cloud Deployment Infrastructure', level=1)
    doc.add_paragraph('Placement: Place this concept inside CHAPTER 4: SYSTEM REQUIREMENTS or CHAPTER 6: SOURCE CODE IMPLEMENTATION (Cloud Deployment section) to illustrate the Heroku/Flask backend deployment.')
    try:
        doc.add_picture(r'C:\Users\shaik\.gemini\antigravity\brain\07bb0db8-8fa8-48b7-b899-0dd18bdfbdc3\cloud_deployment_concept_1773395792039.png', width=Inches(5))
    except Exception as e:
        doc.add_paragraph(f"Could not load image: {e}")

    doc.save('Project_Images_For_Logbook.docx')
    print("Project_Images_For_Logbook.docx generated.")

if __name__ == '__main__':
    create_images_doc()
