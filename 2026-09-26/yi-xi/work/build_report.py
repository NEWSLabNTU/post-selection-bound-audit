from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from pypdf import PdfReader
out='outputs/F1Tenth_Weekly_Research_Report_2026-09-17.pdf'
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='ReportTitle',fontName='Helvetica-Bold',fontSize=20,leading=24,textColor=colors.HexColor('#17324d'),spaceAfter=12))
styles.add(ParagraphStyle(name='SectionTitle',fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=colors.HexColor('#17324d'),spaceBefore=12,spaceAfter=5))
styles.add(ParagraphStyle(name='ReportBody',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=6))
story=[]
def p(text,style='ReportBody'): story.append(Paragraph(text,styles[style]))
p('Week 2 Personal Research Journal','ReportTitle')
p('<b>Entry title:</b> Team Formation and Preparation for the Second F1Tenth Vehicle<br/><b>Date:</b> September 17, 2026<br/><b>Author:</b> Yiming Lu<br/><b>Project:</b> F1Tenth Group - Second Vehicle Setup')
p('1. Header &amp; Context','SectionTitle')
p('<b>Project objective:</b> Set up a second F1Tenth vehicle with the same functionality as the first vehicle.')
p('<b>Goal for this entry:</b> Confirm group assignments and prepare to become familiar with the first vehicle\'s technical architecture, ROS 2, and VESC Tool.')
p('2. Methodology &amp; Execution','SectionTitle')
p('This week was limited to group formation. Group assignments were confirmed, and the planned work centers on setting up the second vehicle. Familiarization with the existing architecture, ROS 2, and VESC Tool remains a learning objective; no hands-on technical work is reported for this entry.')
p('<b>Setup, code, and procedures:</b> No experiments, software configuration, code execution, or data collection were conducted. Experimental parameters, software versions, commands, random seeds, and run paths are therefore not applicable to this entry.')
p('3. Results &amp; Observations','SectionTitle')
p('The main outcome was completion of group formation. No measurements, terminal logs, output files, plots, or diagnostic images were generated. No failed runs or unexpected technical behavior were observed because testing had not yet begun.')
p('4. Analysis &amp; Reflection','SectionTitle')
p('No experimental evidence is available yet to assess vehicle performance or localization accuracy. An initial review of the first vehicle\'s architecture will help identify the functions and configuration needed for the second vehicle. There are no troubleshooting findings or literature connections to report this week.')
p('5. Next Steps &amp; Open Questions','SectionTitle')
p('<b>Planned actions for next week:</b><br/>1. Review the first vehicle\'s architecture and become familiar with ROS 2 sensor interfaces and basic VESC Tool operation.<br/>2. Verify access to the second vehicle\'s LiDAR data and the intended IMU data through VESC, including timestamps, coordinate frames, and message formats.<br/>3. Begin exploring LiDAR-IMU fusion and define a comparison test to evaluate whether it improves localization and heading estimates.')
p('<b>Open questions:</b> What localization method and functions does the first vehicle currently use? Can the required LiDAR and IMU streams be acquired reliably? Which fusion approach and evaluation criteria are appropriate?')
def footer(c,d):
 c.setStrokeColor(colors.HexColor('#d7e0e8')); c.line(44,39,551,39)
 c.setFont('Helvetica',8); c.setFillColor(colors.HexColor('#627181')); c.drawString(44,26,'F1Tenth | Weekly Research Activities | September 17, 2026'); c.drawRightString(551,26,str(d.page))
doc=SimpleDocTemplate(out,pagesize=(595.28,841.89),rightMargin=44,leftMargin=44,topMargin=38,bottomMargin=50)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
r=PdfReader(out)
print('Pages:',len(r.pages))
print('Text length:',len(r.pages[0].extract_text()))

