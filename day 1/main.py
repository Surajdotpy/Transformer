A = [2,3]
B = [4,1]

result = []

for i in range(len(A)):
    result.append(A[i] + B[i])
print(result)

A = [2,3]
B = [4,5]

dot = 0

for i in range(len(A)):
    dot += A[i] * B[i]

print(dot)


# Inputs
price = 2
camera = 3
battery = 1

# Weights
w_price = 0.8
w_camera = 0.5
w_battery = 0.2

# Neuron 1 (price)
n1 = price * w_price

# Neuron 2 (camera)
n2 = camera * w_camera

# Neuron 3 (battery)
n3 = battery * w_battery

# Final neuron (combines all)
output = n1 + n2 + n3

print(output)