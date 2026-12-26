import platform 
import psutil
print ("Processor :",platform.processor)
print("Architecture :",platform.machine)
print("physical cores:",psutil.cpu_count(logical= False))
print("logical cores : ",psutil.cpu_count(logical=False))


RAM = psutil.virtual_memory()

print("total RAM :",RAM.total / (1024**3) , "GB")

HDD = psutil.disk_usage("/")
print("total disk size",HDD.total/(1024**3)),"GB"
print("used size : ",  HDD.used / (1024**3))
print("free Disk size : ",  HDD.free / (1024**3))