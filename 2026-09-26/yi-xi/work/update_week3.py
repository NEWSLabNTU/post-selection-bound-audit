from pathlib import Path
p=Path('work/build_week3.py')
t=p.read_text(encoding='utf-8-sig')
t=t.replace('Paragraph, PageBreak','Paragraph, PageBreak, Preformatted')
t=t.replace("'Changed the acceleration representation to m/s<super>2</super> and adjusted the associated code to accommodate the unit conversion.'", "'Converted acceleration from g to m/s<super>2</super> and angular velocity from deg/s to rad/s in vesc_driver.cpp; repeated the manual rotation test.'")
replacements={
"p('<b>Reproducibility record:":"p('<b>Reproducibility record:</b> The shared record identifies ~/newf1_ws, vesc_driver.cpp, /sensors/imu/raw, and frame_id = imu. It reports approximately 50 Hz publication, without a reproduced frequency log. Relevant code and commands are included in the appendix; versions and commit hashes remain unspecified.')",
"p('The principal result": "p('The IMU stream was published with corrected acceleration and angular-velocity units. I reported successful connection to Cartographer; however, the shared record ends before the base_link-to-imu TF check and Cartographer launch verification. End-to-end fusion remains unverified by the supplied evidence.')",
"p('<b>Unexpected behavior:": "p('<b>Unexpected behavior:</b> A restart failed during troubleshooting. In the shared record, I clarified that I had forgotten to connect the power supply and then successfully restarted the vehicle. This explains the restart difficulty without attributing it to the code changes.')",
"p('<b>Raw outputs and visual artifacts:": "p('<b>Recorded observations:</b> The shared conversation transcribes stationary acceleration as x = -0.0002 to 0.033, y = -0.137 to -0.080, and z = 10.00 to 10.02 m/s<super>2</super>. Manual rotation peaked at about 110.95 before gyro conversion and 2.54 rad/s in a later test after conversion. These are separate hand rotations, not matched trials. Original image attachments were not available for independent inspection; values are taken from the conversation text [1].')",
"p('<b>Interpretation:": "p('<b>Interpretation:</b> Both acceleration and angular-velocity units required correction. The near-gravity stationary acceleration and plausible post-conversion rotation readings support the unit corrections. They do not by themselves establish sensor-frame alignment or improved localization. The earlier gyro readings were mostly stationary noise, prompting a clearer rotation test.')",
"p('<b>Troubleshooting and deductions:": "p('<b>Troubleshooting and deductions:</b> I checked the published IMU topic, corrected the acceleration units, repeated the rotation test to investigate gyro units, and applied the angular-velocity conversion. A rebuild and renewed terminal checks followed. Separately, checking the power connection resolved the restart problem.')",
"p('<b>Literature connections:": "p('<b>Reference context:</b> The supplied sources are a project repository and the shared troubleshooting conversation, not research papers. No DOI or formal literature comparison was recorded. Source links appear in the appendix.')",
"p('1. Refine the Cartographer": "p('1. Verify the base_link-to-imu TF, the LiDAR frame, the IMU remapping, and IMU enablement in Cartographer before refining fusion. The shared record identifies tracking_frame = &quot;base_link&quot; and IMU frame_id = &quot;imu&quot;.')"
}
lines=t.splitlines()
for i,line in enumerate(lines):
 for prefix,new in replacements.items():
  if line.startswith(prefix): lines[i]=new; break
t='\n'.join(lines)
appendix='''story.append(PageBreak())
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
p('Sources','HeadX')
p('[1] <link href="https://chatgpt.com/share/6ab78411-ce74-83e8-b27c-8afb4d7054bd" color="#175b91">Shared troubleshooting conversation: IMU integration into Cartographer</link>. Numerical readings above are transcribed from its assistant summaries of uploaded screenshots, not independently extracted raw logs.<br/>[2] <link href="https://github.com/weiks-solab/f1tenth" color="#175b91">weiks-solab/f1tenth</link>, the project repository identified in [1]; no revision was specified or audited for this report.')
'''
t=t.replace('def footer(c,d):',appendix+'\ndef footer(c,d):').replace('assert len(r.pages)==2','assert len(r.pages)==3')
p.write_text(t,encoding='utf-8')
