"""
Scenario 
You are a cybersecurity analyst who has received a shipment of encrypted log files. Your task is to estimate how long it will take to transfer the data over the network, and how much storage space will be required using disks and USB drives.
1 MB = 8 Mb
1 GB = 1024 MB
Storage devices are fully usable. Ignore file-system overhead.
 A USB drive has a capacity of 4 GB
 Instruction 
 Write a Python program named assignment_week2.py.
Ask the User to Enter
• The total size of all log files, in MB.
• The network speed, in Mbps.
• The total number of log files.
• The capacity of one disk, in GB.
Calculate and Display
• The total size in MB and in Mb.
• The transfer time in seconds, minutes, and hours.
• The number of full disks required.
• The leftover MB after filling the full disks.
• The total number of disks needed.
• The average file size in MB.
• The number of full USB drives needed.
• The leftover MB after filling the full USB drives.
• The total number of USB drives needed."""
#*****************Solution*****************
# Declaring constants 
USB_CAPACITY_MB = 4 * 1024
# declaring and storage of variables : total size of log files in MB, network speed, and number of all logogiles 
total_size_MB = float(input("enter the total size of all log files in MB : "))
network_speed = float(input("enter the network speed in Mbps "))
logfiles_total_number = int(input("enter the total number of logfiles "))
disk_capacity = float(input("enter the full capacity of one disk in GB "))
total_size_Mb = total_size_MB * 8
print(f"the total size of received files in Mb is {total_size_Mb}")
#Calculation  of tranfer time 
transfertime_hours = (total_size_Mb / network_speed) // (60*60)
transfertime_minutes  = ((total_size_Mb / network_speed) % (60*60))//60
transfer_time_in_seconds = ((total_size_Mb / network_speed) % (60*60)) % 60

print(f"the transfer time is {int(transfertime_hours)} h {int(transfertime_minutes)} min and {int(transfer_time_in_seconds)} s ")
#Calculation of full disks required 
full_disks_rquired =  total_size_MB // (disk_capacity * 1024)
leftover_MB =  total_size_MB % (disk_capacity * 1024)
total_needed_disks = full_disks_rquired + ((leftover_MB/ (disk_capacity * 1024))> 0) #Using boolean operator to detemine if there is an incomplete disk required
print(f"total needed disks is {total_needed_disks} , {full_disks_rquired} completely full ")
average_file_size_MB = total_size_MB / logfiles_total_number
print(f"the average files size is : {average_file_size_MB:.2f}" )
full_usb_usb_needed = total_size_MB // (USB_CAPACITY_MB)
leftover_MB_usb =  total_size_MB % ( USB_CAPACITY_MB)
total_usb_needed = full_usb_usb_needed + ((leftover_MB_usb) > 0) #Using boolean operator to detemine if there is an incomplete usb required
print(f"total needed usb is {total_usb_needed} , {full_usb_usb_needed} completely full ")