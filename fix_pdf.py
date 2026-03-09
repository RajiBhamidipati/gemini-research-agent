content = open("research_planner_executor_agent.py").read()

old = '''    def generate_pdf(text):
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
                pdf.multi_cell(0, 6, clean)'''

new = '''    def generate_pdf(text):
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
                pdf.multi_cell(w, 6, clean)'''

if old in content:
    open("research_planner_executor_agent.py", "w").write(content.replace(old, new))
    print("Done")
else:
    print("Still not found")
