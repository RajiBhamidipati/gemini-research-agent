content = open("research_planner_executor_agent.py").read()

old = '''    st.download_button("📥 Download Report", st.session_state.synthesis_text, "research_report.md", "text/markdown")'''

new = '''    from fpdf import FPDF
    import unicodedata

    def generate_pdf(text):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=11)
        pdf.set_margins(20, 20, 20)
        for line in text.split("\\n"):
            clean = unicodedata.normalize("NFKD", line).encode("ascii", "ignore").decode("ascii")
            if clean.startswith("## "):
                pdf.set_font("Helvetica", "B", 14)
                pdf.multi_cell(0, 8, clean[3:])
                pdf.set_font("Helvetica", size=11)
            elif clean.startswith("### "):
                pdf.set_font("Helvetica", "B", 12)
                pdf.multi_cell(0, 7, clean[4:])
                pdf.set_font("Helvetica", size=11)
            elif clean.strip() == "":
                pdf.ln(3)
            else:
                pdf.multi_cell(0, 6, clean)
        return bytes(pdf.output())

    pdf_bytes = generate_pdf(st.session_state.synthesis_text)
    st.download_button("📥 Download Report (PDF)", pdf_bytes, "research_report.pdf", "application/pdf")'''

open("research_planner_executor_agent.py", "w").write(content.replace(old, new))
print("Done")
