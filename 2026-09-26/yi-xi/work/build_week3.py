from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak, Preformatted
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from pypdf import PdfReader
out='outputs/Week_3_Personal_Research_Journal_Yiming_Lu.pdf'
s=getSampleStyleSheet()
s.add(ParagraphStyle(name='TitleX',fontName='Helvetica-Bold',fontSize=20,leading=25,textColor=colors.HexColor('#17324d'),spaceAfter=12))
s.add(ParagraphStyle(name='HeadX',fontName='Helvetica-Bold',fontSize=11,leading=15,textColor=colors.HexColor('#17324d'),spaceBefore=11,spaceAfter=5))
s.add(ParagraphStyle(name='BodyX',fontName='Helvetica',fontSize=10.5,leading=15,spaceAfter=7))
story=[]
def p(t,style='BodyX'): story.append(Paragraph(t,s[style]))
p('Week 3 Personal Research Journal','TitleX')
p('<b>Entry title:</b> VESC IMU Integration into ROS 2 and Cartographer<br/><b>Date:</b> September 24, 2026<br/><b>Author:</b> Yiming Lu<br/><b>Project:</b> F1Tenth Group - Second Vehicle Setup')
p('1. Header &amp; Context','HeadX')
p('<b>Project objective:</b> Set up a second F1Tenth vehicle with the same functionality as the first vehicle.')
p('<b>Goal for this entry:</b> Extract the vehicle\'s VESC IMU data using VESC Tool and route the IMU stream through ROS 2 into the existing Cartographer architecture, preparing it for alignment and fusion with LiDAR data.')
p('2. Methodology &amp; Execution','HeadX')
p('<b>Setup:</b> The work involved the vehicle\'s LiDAR, the VESC IMU data stream, VESC Tool, ROS 2, and the existing Cartographer configuration. The checks included a 90-degree rotation test and acceleration-unit calibration.')
p('<b>Chronological procedure:</b>')
steps=[
'Checked whether LiDAR-based localization and the IMU data stream were operating normally.',
'Attempted to extract the IMU data using VESC Tool.',
'Modified the relevant code to route the IMU stream through ROS 2 into Cartographer.',
'Performed a 90-degree rotation test and checked the IMU units. The initial integration attempt and rotation test revealed a unit mismatch: acceleration was represented in g rather than m/s<super>2</super>.',
'Converted acceleration from g to m/s<super>2</super> and angular velocity from deg/s to rad/s in vesc_driver.cpp; repeated the manual rotation test.',
'Tested the modified data transmission in the terminal and successfully connected the IMU stream to Cartographer.'
]
for i,t in enumerate(steps,1): p(f'{i}. {t}')
p('<b>Reproducibility record:</b> The shared record identifies ~/newf1_ws, vesc_driver.cpp, /sensors/imu/raw, and frame_id = imu. It reports approximately 50 Hz publication, without a reproduced frequency log. Relevant code and commands are included in the appendix; versions and commit hashes remain unspecified.')
p('3. Results &amp; Observations','HeadX')
p('The IMU stream was published with corrected acceleration and angular-velocity units. I reported successful connection to Cartographer; however, the shared record ends before the base_link-to-imu TF check and Cartographer launch verification. End-to-end fusion remains unverified by the supplied evidence.')
story.append(PageBreak())
p('Week 3 | Results and Reflection','TitleX')
p('<b>Unexpected behavior:</b> A restart failed during troubleshooting. In the shared record, I clarified that I had forgotten to connect the power supply and then successfully restarted the vehicle. This explains the restart difficulty without attributing it to the code changes.')
p('<b>Recorded observations:</b> The shared conversation transcribes stationary acceleration as x = -0.0002 to 0.033, y = -0.137 to -0.080, and z = 10.00 to 10.02 m/s<super>2</super>. Manual rotation peaked at about 110.95 before gyro conversion and 2.54 rad/s in a later test after conversion. These are separate hand rotations, not matched trials. Original image attachments were not available for independent inspection; values are taken from the conversation text.')
p('4. Analysis &amp; Reflection','HeadX')
p('<b>Interpretation:</b> Both acceleration and angular-velocity units required correction. The near-gravity stationary acceleration and plausible post-conversion rotation readings support the unit corrections. They do not by themselves establish sensor-frame alignment or improved localization. The earlier gyro readings were mostly stationary noise, prompting a clearer rotation test.')
p('<b>Troubleshooting and deductions:</b> I checked the published IMU topic, corrected the acceleration units, repeated the rotation test to investigate gyro units, and applied the angular-velocity conversion. A rebuild and renewed terminal checks followed. Separately, checking the power connection resolved the restart problem.')
p('<b>Limits of the findings:</b> Successful data reception does not establish that the two sensors are well aligned or that fusion improves localization. The rotation test did not produce a recorded numerical alignment error, and no before-and-after performance comparison is available yet.')
p('<b>Reference context:</b> The supplied sources are a project repository and the shared troubleshooting conversation, not research papers. No DOI or formal literature comparison was recorded.')
p('5. Next Steps &amp; Open Questions','HeadX')
p('<b>Immediate action items:</b>')
p('1. Verify the base_link-to-imu TF, the LiDAR frame, the IMU remapping, and IMU enablement in Cartographer before refining fusion. The shared record identifies tracking_frame = &quot;base_link&quot; and IMU frame_id = &quot;imu&quot;.')
p('2. Test the combined data streams during controlled vehicle motion and record outputs to evaluate localization and heading behavior.')
p('3. Measure latency in the sensor-to-Cartographer data path, identify likely sources of delay, and compare latency before and after targeted adjustments.')
p('<b>Unresolved questions:</b> Are the IMU and LiDAR coordinate frames and timestamps aligned adequately? Does the fused estimate improve on the current localization behavior? Where does the largest delay occur, and how can it be reduced without degrading data quality?')
story.append(PageBreak())
p('Appendix | Code and Run Record','TitleX')
p('A. Unit conversion in vesc_driver.cpp','HeadX')
p('The following excerpt is the conversion code shown in the shared record. Later reported readings support the corrections; a repository diff or commit was not supplied. Quaternion assignments remain unchanged.')
s.add(ParagraphStyle(name='CodeX',fontName='Courier',fontSize=8,leading=10,spaceAfter=6))
def code(text): story.append(Preformatted(text,s['CodeX']))
code("""constexpr double G = 9.80665;
constexpr double DEG_TO_RAD = M_PI / 180.0;

std_imu_msg.linear_acceleration.x = imuData->acc_x() * G;
std_imu_msg.linear_acceleration.y = imuData->acc_y() * G;
std_imu_msg.linear_acceleration.z = imuData->acc_z() * G;

std_imu_msg.angular_velocity.x = imuData->gyr_x() * DEG_TO_RAD;
std_imu_msg.angular_velocity.y = imuData->gyr_y() * DEG_TO_RAD;
std_imu_msg.angular_velocity.z = imuData->gyr_z() * DEG_TO_RAD;

std_imu_msg.orientation.w = imuData->q_w();
std_imu_msg.orientation.x = imuData->q_x();
std_imu_msg.orientation.y = imuData->q_y();
std_imu_msg.orientation.z = imuData->q_z();""")
p('B. Commands documented in the troubleshooting record','HeadX')
p('Topic inspection was followed by reported results. The rebuild sequence below was prescribed in the conversation; a complete build log was not provided.')
code("""ros2 topic echo /sensors/imu/raw
ros2 topic echo /sensors/imu/raw --field angular_velocity.z
cd ~/newf1_ws
colcon build --packages-select vesc_driver
source install/setup.bash""")
p('C. Cartographer configuration and pending checks','HeadX')
p('The conversation proposes the launch remapping below and identifies tracking_frame = "base_link". It ends by requesting TF checks; their outputs and the final running configuration are not included.')
code("""remappings = [
    ('scan', '/scan'),
    ('imu', '/sensors/imu/raw')
]

ros2 run tf2_ros tf2_echo base_link imu
ros2 run tf2_ros tf2_echo base_link laser
ros2 topic echo /scan --once""")
p('The laser-frame check is conditional on the actual /scan header.frame_id. A pre-conversion peak of 110.95 deg/s converts mathematically to approximately 1.94 rad/s; this is a calculated value, distinct from the later observed 2.54 rad/s peak.')

def footer(c,d):
 c.setStrokeColor(colors.HexColor('#d7e0e8')); c.line(44,39,551,39)
 c.setFont('Helvetica',8); c.setFillColor(colors.HexColor('#627181'))
 c.drawString(44,26,'Yiming Lu | F1Tenth | September 24, 2026'); c.drawRightString(551,26,str(d.page))
SimpleDocTemplate(out,pagesize=(595.28,841.89),leftMargin=44,rightMargin=44,topMargin=38,bottomMargin=50).build(story,onFirstPage=footer,onLaterPages=footer)
r=PdfReader(out)
print('Pages:',len(r.pages))
assert len(r.pages)==3
assert 'Yiming Lu' in r.pages[0].extract_text()
