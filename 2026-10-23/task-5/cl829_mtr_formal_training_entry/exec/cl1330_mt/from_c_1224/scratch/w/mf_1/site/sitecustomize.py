import os
os.uname=lambda:type('u',(),{'nodename':'pc'})()
os.getuid=lambda:0
