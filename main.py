import streamlit as st
import PyPDF2
import io
import ollama


st.set_page_config(page_title="Resume Screener", page_icon=":memo:", layout="centered")
st.title("Resume Screener")
st.markdown("Upload a resume and get a AI powered feedback taloring your needs by screening!")

uploaded_file = st.file_uploader("Upload your resume", type="pdf")
job_role = st.text_input("Enter the job role you are applying for (optional)")

analyze_button = st.button("Analyze Resume")

def extract_text_from_pdf(file_content):
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def extract_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(uploaded_file.read())
    return uploaded_file.read().decode("utf-8")

if analyze_button and uploaded_file is not None:
    try:
        resume_text = extract_from_file(uploaded_file)
        if not resume_text.strip():
            st.stop()

        system_prompt = """
        You resume reviewer with years of experience in HR and have a deep understanding of the job roles and requirements.
        """
        prompt = f"""Analyze the following resume for the job role please analyse the following aspects:
        1.Content clarity and impact
        2.Techinical skills alignment
        3.Experience relevance
        4.Certifications and licenses
        5.Projects and achievements
        6.specific improvements for {job_role if job_role else "general job applications"}
        
        resume_content : {resume_text}
        please provide your analysis in a clear and concise manner.
        """
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
        response = ollama.chat(
            model="llama3.2",
            messages=messages,
        )
        feedback = response["message"]["content"].strip()
        st.success("Resume analysis complete!")
        st.write(feedback)
    except Exception as e:
        st.error(f"Error: {e}")
