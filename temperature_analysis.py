# Name: Antony Joseph
# Roll Number: IITP_AIMLTN_2602615
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")

temperatures = [28, 32, 35, 29, 31, 27, 30]

low = temperatures[0]
high = temperatures[0] 

# to find the highest and lowest temperature

for t in temperatures:
    if t < low:
        low = t
    if t > high:
        high = t

print("Lowest Temperature:", low, "°C")

print("Highest Temperature:", high, "°C")


print("\n===== Task 2: Count Hot Days =====")

temperatures = [28, 32, 35, 29, 31, 27, 30]

hot_days = 0

for t in temperatures:
    if t <= 30:
        continue   # Skip days that are not hot
    
    hot_days += 1  # Count only temperatures above 30°C

print("Hot Days (>30°C):", hot_days)


print("\n===== Task 3: Alert System =====")


temperatures = [28, 32, 35, 40, 31, 33, 30]

hot_days = 0

for day in range(len(temperatures)):
    
    temp = temperatures[day]

    if temp >= 40:
        print("Hot Days before alert:", hot_days)
        print("Alert! Extreme temperature", temp, "°C detected on Day", day + 1)
        break
    
    if temp > 30:
        hot_days += 1
