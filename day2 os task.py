# Task-1: organize files by extension in a folder using "os"

import os
import shutil
folder_path = "C:\\Users\\hp\\Desktop\\Desk data\\TMC BILLING"

for filename in os.listdir(folder_path):
	if os.path.isfile(os.path.join(folder_path, filename)):
		file_ext = filename.split(','[-1])
		folder_name = os.path.join(folder_path, filename)
		if not os.path.exists(folder_path):
			os.makedirs(folder_name)
			shutil.move(os.path.join(folder_path, filename),os.path.join(folder_name, filename))



#Task-2: write a program to send a simple email to given receipent.Subject - Test Mail,Body: Test mail using python

import smtplib

sender = "nirmalas1808@gmail.com"
password = "purvik@2022"
receiver = "janapareddyprabhasri@gmail.com"
subject = "Test Mail using Python"
try:

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, receiver,"subject: test mail\n\nTest mail")
    server.quit()
    print("email sent!")
except Exception as e:
   print(f"error: {e}")



#Task-3: write a program to convert a dictionary into JSON object and viceversa.
import json
person_dict = {"name":"jaikrithik", "age":8, "city":"vizag"}

person_json = json.dumps(person_dict)
print("json:", person_json)
person_dict_again = json.loads(person_json)
print("dictionary:",  person_dict_again)


#task-4: write a program to open "cmd" and close it aumatically 

import os
import time
os.system("start cmd")
time.sleep(60)
os.system("taskkill /f /im cmd.exe")