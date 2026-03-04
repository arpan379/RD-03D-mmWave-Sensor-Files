from rd03d import RD03D
import time
import csv
file_name=""
posture_list = ['standing_to_sitting','sitting_to_standing','falling_from_standing','falling_from_sitting','comming_in','going_out','walking','running','jumping','squatting']

print('Total Postures and their corresponding index :\n')
for i in range(0,len(posture_list)):
    print(f"{posture_list[i]} : {i+1}")

person_index = int(input('Enter person index for this reading : '))

posture_index = int(input('Enter posture index for this reading : '))
if posture_index > len(posture_list) or posture_index < 0 :
    posture_index = int(input('Please enter a valid posture index : '))
    
sample_index = int(input('Enter sample index fot this reading : '))

file_name = f"person{person_index}_{posture_list[posture_index-1]}_sample{sample_index}"

f = open(f"mmWavesensor_{file_name}_data.csv","w", newline="")
f.truncate()
    
# Initialize radar with Pi 5 UART settings
radar = RD03D()  # Uses /dev/ttyAMA0 by default

print(f"\n\nstarting {file_name}\n\n")

for i in range(1,4):
    print(f"{i}...")
    time.sleep(1)

radar.set_multi_mode(True)   # Switch to multi-target mode
start_time = time.time()
cnt=0

while True:
    if radar.update():
        target1 = radar.get_target(1)

        presence = "UNDETECTED" if target1.distance == 0 else "DETECTED"
            
        current_time = (time.time() - start_time)
        
        print(f"count: {cnt}  dist: {target1.distance} mm  Angle: {target1.angle} deg  Speed: {target1.speed} cm/s  X: {target1.x} mm  Y: {target1.y} mm  Presence: {presence}  Current_time: {current_time}") 
        
        csvelements = [cnt,target1.distance,target1.angle,target1.speed,target1.x,target1.y,presence,current_time]
        writer = csv.writer(f,delimiter=",")
        writer.writerow(csvelements)
    else:
        print('No radar data received.')
    cnt+=1 
    time.sleep(0.2)
f.close()