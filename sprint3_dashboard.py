import matplotlib.pyplot as plt

def predict_temperature(x):
    return 1 * x ** 2 - 4 * x + 5

def predict_humidity(x):
    return 0.5 * x ** 2 - 2 * x + 10

def predict_pressure(x):
    return 1.2 * x

x_values = list(range(11))
temps = [predict_temperature(x) for x in x_values]
hums = [predict_humidity(x) for x in x_values]
press = [predict_pressure(x) for x in x_values]

plt.plot(x_values, temps, label='Temperature (°C)')
plt.plot(x_values, hums, label='Humidity (%)')
plt.plot(x_values, press, label='Pressure (hPa)')
plt.title('Weather Predictions Dashboard')
plt.xlabel('Time Step (x)')
plt.ylabel('Values')
plt.legend()
plt.grid(True)
plt.show()
