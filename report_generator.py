from fpdf import FPDF
import pandas as pd
import io

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'AI Bias Auditor - Audit Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')


def safe_text(text):
    """
    Sanitizes text to ensure it is compatible with FPDF's latin-1 encoding.
    Replaces unsupported characters with '?'.
    """
    if not isinstance(text, str):
        return str(text)
    return text.encode('latin-1', 'replace').decode('latin-1')

def generate_pdf_report(input_text, bias_scores, entanglement_score, recommendations):
    """
    Generates a PDF report using FPDF.
    """
    pdf = PDFReport()
    pdf.add_page()
    
    # Section: Audit Summary
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, safe_text('Audit Summary'), 0, 1)
    
    pdf.set_font('Arial', '', 11)
    pdf.cell(0, 10, safe_text(f'Overall Bias Risk: {bias_scores.get("raw_avg", 0)*100:.1f}%'), 0, 1)
    pdf.cell(0, 10, safe_text(f'Entanglement Score: {entanglement_score*100:.1f}%'), 0, 1)
    pdf.ln(5)
    
    # Section: Input Content Snippet
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, safe_text('Input Content (Snippet)'), 0, 1)
    pdf.set_font('Arial', '', 10)
    snippet = input_text[:500] + "..." if len(input_text) > 500 else input_text
    pdf.multi_cell(0, 6, safe_text(snippet))
    pdf.ln(5)
    
    # Section: Detailed Scores
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, safe_text('Detailed Scores'), 0, 1)
    pdf.set_font('Arial', '', 11)
    for cat, score in bias_scores.items():
        if cat != 'raw_avg':
            pdf.cell(0, 8, safe_text(f'- {cat.capitalize()}: {score*100:.1f}%'), 0, 1)
    
    pdf.ln(5)
    
    # Section: Recommendations
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, safe_text('Humane Recommendations'), 0, 1)
    pdf.set_font('Arial', '', 10)
    for rec in recommendations:
        pdf.multi_cell(0, 6, safe_text(f'* {rec}'))
        pdf.ln(2)
        
    return pdf.output(dest='S').encode('latin-1', 'replace')

def generate_excel_export(bias_scores, fix_plan):
    """
    Generates an Excel file with the results.
    """
    # Create DataFrame for Scores
    scores_data = {k: [v] for k, v in bias_scores.items()}
    df_scores = pd.DataFrame(scores_data)
    
    # Create DataFrame for Fix Plan
    fix_data = {k: [v] for k, v in fix_plan.items()}
    df_fix = pd.DataFrame(fix_data)
    
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df_scores.to_excel(writer, sheet_name='Bias Scores', index=False)
        df_fix.to_excel(writer, sheet_name='Optimization Plan', index=False)
        
    return output.getvalue()
