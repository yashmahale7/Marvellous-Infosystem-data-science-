import platform 
import psutil
print ("Processor :",platform.processor)
print("Architecture :",platform.machine)
print("physical cores:",psutil.cpu_count(logical= False))
print("logical cores : ",psutil.cpu_count(logical=False))