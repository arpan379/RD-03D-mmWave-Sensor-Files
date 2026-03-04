from rd03d import RD03D
from scd1306 import SSD1306_I2C
import time
from datetime import datetime
import csv

oled = SSD1306_I2C(128, 64)

oled.fill(1)
oled.show()
time.sleep(2)
oled.fill(0)
oled.show()
oled.text("mmWaveSensor", 20, 30)
oled.show()
time.sleep(5)
oled.fill(0)
oled.show()
oled.text("Give INPUT", 40, 30)
oled.show()


file_name=""
posture_list = ['standing','sitting','lying','standing_to_sitting','sitting_to_standing','falling_from_standing','falling_from_sitting','walking','comming_in_from_LEFT','going_out_to_LEFT','comming_in_from_RIGHT','going_out_to_RIGH']
z=1

while z:
    print('Total Postures and their corresponding index :\n')
    for i in range(0,len(posture_list)):
        print(f"{posture_list[i]} : {i+1}")

    person_index = int(input('Enter person index for this reading : '))

    posture_index = int(input('Enter posture index for this reading : '))
    if posture_index > len(posture_list) or posture_index < 0 :
        posture_index = int(input('Please enter a valid posture index : '))
    
    Total_samples = int(input('Enter total number of samples for this reading : '))
    
    reading_time = int(input('Enter reading_time in sec for this reading : '))

    sample_index = 1
    while y:

        oled.fill(0)
        oled.show()
        oled.text(f"Person Index: {person_index}", 0, 0)
        oled.text(f"Posture Index: {posture_index}", 0, 10)
        oled.text(f"Sample Index: {sample_index}", 0, 20)
        oled.text(f"Total Reading Time: {reading_time}sec", 0, 40)
        oled.show()

        file_name = f"person{person_index}_{posture_list[posture_index-1]}_sample{sample_index}_for{reading_time}sec"

        f = open(f"mmWavesensor_{file_name}_data.csv","w", newline="")
        f.truncate()


        radar = RD03D()  #/dev/ttyAMA0 by default

        print(f"\n\nstarting {file_name}\n\n")

        for i in range(1,4):
            oled.fill(0)
            oled.show()
            oled.text(f"Starting in : {4-i}", 0, 0)
            oled.show()
            time.sleep(1)

        radar.set_multi_mode(False)  
        x = True
        while x:
            current_time = (time.time() - start_time)
            if radar.update():
                target1 = radar.get_target(1)

                now = datetime.now()
                year = now.year
                month = now.month
                day = now.day
                hour = now.hour
                minute = now.minute
                second = now.second
                microsecond = now.microsecond

                presence = "UNDETECTED" if target1.distance == 0 else "DETECTED"

                print(f"count: {cnt}  dist: {round(target1.distance,3)} mm  Angle: {round(target1.angle,3)} deg  Speed: {target1.speed} cm/s  X: {target1.x} mm  Y: {target1.y} mm  Presence: {presence}  Current_time: {hour}:{minute}:{second}.{microsecond}  Current_time: {day}/{month}/{year}\n")

                oled.fill(0)
                oled.show()
                oled.text(f"Dist= {round(target1.distance,3)}mm", 0, 0)
                oled.text(f"Angle= {round(target1.angle,3)}deg", 0, 10)
                oled.text(f"Speed= {target1.speed} cm/s", 0, 20)
                oled.text(f"X= {target1.x}mm", 0, 30)
                oled.text(f"Y= {target1.y}mm", 0, 40)

                oled.text(f"{day}/{month}/{year}  Time= {hour}:{minute}:{second}", 0, 50)
                oled.show()

                csvelements = [cnt,target1.distance,target1.angle,target1.speed,target1.x,target1.y,presence,year,month,day,hour,minute,second,microsecond]
                writer = csv.writer(f,delimiter=",")
                writer.writerow(csvelements)
            else:
                print('No radar data received.')
            cnt+=1
            time.sleep(0.2)
            if current_time >= reading_time:
                x = False
        f.close()
        sample_index = sample_index + 1
        if sample_index > Total_samples:
            y = False
        else:
            y = int(input(f"Enter 1 to start taking readings for Person {person_index} Posture {posture_index} Sample {sample_index} for {reading_time}sec: "))


    z = int(input("Enter 1 to restart: "))
