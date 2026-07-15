with open("system.log","r") as file:
    for line in file:
        if "ERROR" in line or"WARNING" in line or "FAILED LOGIN" in line:
            print("ALERT",line.strip())
            with open("alerts.txt","a") as alert_file:
                alert_file.write(line)