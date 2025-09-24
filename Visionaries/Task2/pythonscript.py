import json
import re

output = {
    "singlephase": {
        "singlephasesinglechannel": [],
        "singlephasefourchannel": [],
        "singlephaseeightchannel": [],
        "singlephasetwelvechannel": []
    },
    "threephase": [],
    "attendancesystem": [],
    "otherdevices": []
}

with open("deviceinputlogs.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    line = line.strip()
    if not line or "device_id" not in line or "timestamp" not in line:
        continue

    try:
        timestamp = re.search(r'"timestamp":\s*"([^"]+)"', line).group(1)
        data = line.split(",")[0].replace("{device_id:", "").strip()
        values = data.split(":")
        device_id = values[0]

        if "plug" in device_id:
            voltage = float(values[1])
            current = float(values[2])
            power = float(values[3])
            activity = bool(int(values[4]))
            output["singlephase"]["singlephasesinglechannel"].append({
                "device_id": device_id,
                "voltage": voltage,
                "current": current,
                "power": power,
                "activity": activity,
                "timestamp": timestamp
            })

        elif "BTB4Channel" in device_id:
    # Four-channel single phase
            voltage = float(values[1])
            current = float(values[2])
            power = float(values[3])
            output["singlephase"]["singlephasefourchannel"].append({
                "device_id": device_id,
                "voltage": voltage,
                "current": current,
                "power": power,
                "timestamp": timestamp
             })

        elif "BTB8Channel" in device_id:
    # Eight-channel single phase
            voltage = float(values[1])
            current = float(values[2])
            power = float(values[3])
            output["singlephase"]["singlephaseeightchannel"].append({
                "device_id": device_id,
                "voltage": voltage,
                "current": current,
                "power": power,
                "timestamp": timestamp
            })

        elif "BTB12Channel" in device_id:
    # Twelve-channel single phase
            voltage = float(values[1])
            current = float(values[2])
            power = float(values[3])
            output["singlephase"]["singlephasetwelvechannel"].append({
                "device_id": device_id,
                "voltage": voltage,
                "current": current,
                "power": power,
                "timestamp": timestamp
            })
        elif device_id.startswith("861192075"):
            voltage1 = float(values[1])
            voltage2 = float(values[2])
            voltage3 = float(values[3])
            current1 = float(values[4])
            current2 = float(values[5])
            current3 = float(values[6])
            power1 = float(values[7])
            power2 = float(values[8])
            loadstatus = int(values[10])
            output["threephase"].append({
                "device_id": device_id,
                "voltage1": voltage1,
                "voltage2": voltage2,
                "voltage3": voltage3,
                "current1": current1,
                "current2": current2,
                "current3": current3,
                "power1": power1,
                "power2": power2,
                "loadstatus": loadstatus,
                "timestamp": timestamp
            })

        # Attendance system devices
        elif "237747" in device_id:
            entry = {
                "device_id": device_id,
                "timestamp": timestamp
            }
            if entry not in output["attendancesystem"]:
                output["attendancesystem"].append(entry)


        else:
            output["otherdevices"].append({
                "device_id": device_id,
                "raw": line,
                "timestamp": timestamp
            })

    except Exception as e:
        print(f"Failed parsing:\n{line}\nReason: {e}")

# Save final JSON
with open("structured_output.json", "w") as f:
    json.dump(output, f, indent=2)

print("structured_output.json created.")