line = "1h 45m,360s,25m,30m 120s,2h 60s"

time = 0

line2 = line.replace(" ", ",")
line3 = line2.split(",")

for n in line3:
    if "h" in n:
        h = n.replace("h", "")
        time += int(h) * 60
    elif "m" in n:
        m = n.replace("m", "")
        time += int(m)
    elif "s" in n:
        s = n.replace("s", "")
        time += int(s) / 60

print(int(time))
