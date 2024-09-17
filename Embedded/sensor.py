import serial
import pynmea2
from gpiozero import DistanceSensor, Buzzer, Button, OutputDevice
# from gpiozero.pins.pigpio import PiGPIOFactory

class Sensor():
    def __init__(self):        
        #gps
        self.gps_serial = serial.Serial('/dev/ttyAMA0',
                    baudrate=9600,
                    parity=serial.PARITY_NONE,
                    stopbits=serial.STOPBITS_ONE)

    def get_obstacle(self):
        #ultrasonic
        ultrasonic = DistanceSensor(echo=27, trigger=17)

        #buzzer
        buzzer = Buzzer(23)
        
        #button
        button = Button(16)
        #while not button.is_pressed:
        while button.is_pressed:
            # dist = ultrasonic.distance
            # print(f"distance: {dist:.1f}")
            if ultrasonic.distance < 0.7:
                buzzer.on()
                print("in range")
            else:
                buzzer.off()
                print("out of range")
        
        return
         
    def get_location(self):
        dataout = pynmea2.NMEAStreamReader()
        data = self.gps_serial.readline()
        if data[0:6] == b"$GPRMC":
            try:
                msg = pynmea2.parse(data.decode('utf-8'))
                lat = msg.latitude
                lng = msg.longitude
                print(f"Latitude: {lat}, Longitude: {lng}")
                return lat, lng
            except pynmea2.ParseError as e:
                print(f"Parse error: {e}")
                return 0.0, 0.0
                
if __name__=='__main__':
        sensor=Sensor()
        sensor.get_obstacle()
        

