# Original grayscale pixel value
pixel_value = 180

# Threshold for binary decision
threshold = 150

# Apply binary threshold:
# If pixel_value is greater than threshold, set to 255 (white), otherwise 0 (black)
if pixel_value > threshold:
    output_value = 255
else:
    output_value = 0

# Display the result
print(output_value)
