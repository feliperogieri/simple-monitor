import sys, time
from pathlib import Path
import clr

sys.path.append(str(Path(__file__).resolve().parent.parent / "bin" / "lhm"))
clr.AddReference("LibreHardwareMonitorLib")
from LibreHardwareMonitor.Hardware import Computer

def abrir():
    pc = Computer()
    pc.isCpuEnabled =  True
    pc.isGpuEnabled = True
    pc.isMemoryEnabled = True
    pc.isMemoryEnabled = True
    pc.isStorageEnabled = True
    pc.isNetworkEnabled = True
    pc.Open()
    return pc

def ler(pc):
    for hw in pc.Hardware:
        hw.Update()
        for sub in hw.SubHardware:
            sub.Update()
        for parte in [hw, *hw.SubHardware]:
            for s in parte.Sensors:
                yield str(hw.HardwareType), str(s.SensorType), s.Name, s.Value
                
if __name__ == "__main__":
    pc = abrir()
    while True:
        for linha in ler(pc):
            print(linha)
        print("-" * 40)
        time.sleep(1)