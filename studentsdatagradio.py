import gradio as gr
class Students:
    def __init__(self, name, rollno, usn):
        self.name=name
        self.rollno=rollno
        self.usn=usn

def create_students(name, rollno, usn):
    students_details1=Students(name, rollno, usn)
    return f"Name: {students_details1.name}\nRoll No: {students_details1.rollno}\nUSN: {students_details1.usn}"

app=gr.Interface(
    fn=create_students,
    inputs=[
        gr.Textbox(label="Enter Name"),
        gr.Textbox(label="Enter Roll No"),
        gr.Textbox(label="Enter USN")
    ],
    outputs=gr.Textbox(label="Student details"),
    title="Students Details App by Vinay",
    description="Enter your details for register for xyz event"
)   

app.launch()
