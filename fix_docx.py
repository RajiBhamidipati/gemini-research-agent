content = open("research_planner_executor_agent.py").read()

old = '''    from fpdf import FPDF
    import unicodedata

    def generate_pdf(text):
        pdf = FPDF()
        pdf.set_margins(15, 15, 15)
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        w = pdf.w - pdf.l_margin - pdf.r_margin
        pdf.set_font("Helvetica", size=11)
        for line in text.split("\\n"):
            clean = unicodedata.normalize("NFKD", line).encode("ascii", "ignore").decode("ascii").strip()
            if not clean:
                pdf.ln(3)
            elif clean.startswith("## "):
                pdf.set_font("Helvetica", "B", 14)
                pdf.multi_cell(w, 8, clean[3:])
                pdf.set_font("Helvetica", size=11)
            elif clean.startswith("### "):
                pdf.set_font("Helvetica", "B", 12)
                pdf.multi_cell(w, 7, clean[4:])
                pdf.set_font("Helvetica", size=11)
            else:
                pdf.multi_cell(w, 6, clean)
        return bytes(pdf.output())

    pdf_bytes = generate_pdf(st.session_state.synthesis_text)
    st.download_button("📥 Download Report (PDF)", pdf_bytes, "research_report.pdf", "application/pdf")'''

new = '''    from docx import Document
    from docx.shared import Pt
    import io

    def generate_docx(text):
        doc = Document()
        doc.add_heading("Research Report", 0)
        for line in text.split("\\n"):
            line = line.strip()
            if not line:
                continue
            elif line.startswith("## "):
                doc.add_heading(line[3:], level=1)
            elif line.startswith("### "):
                doc.add_heading(line[4:], level=2)
            elif line.startswith("* ") or line.startswith("- "):
                doc.add_paragraph(line[2:], style="List Bullet")
            elif line[0].isdigit() and ". " in line[:4]:
                doc.add_paragraph(line, style="List Number")
            else:
                p = doc.add_paragraph()
                parts = line.split("**")
                for idx, part in enumerate(parts):
                    run = p.add_run(part)
                    run.bold = (idx % 2 == 1)
                    run.font.size = Pt(11)
        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()

    docx_bytes = generate_docx(st.session_state.synthesis_text)
    st.download_button("📥 Download Report (.docx)", docx_bytes, "research_report.docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document")'''

if old in content:
    open("research_planner_executor_agent.py", "w").write(content.replace(old, new))
    print("Done")
else:
    print("Pattern not found")
