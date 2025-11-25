
# import qrcode

# data = input("Enter the text or URL: ").strip()

# filename = input("Enter the filename: ").strip()

# qr = qrcode.QRCode(box_size=10, border=4)
# qr.add_data(data)

# image = qr.make_image(fill_color="black", back_color="white")

# image.save(filename)
# print(f"QR code saved as {filename}")

#
#
#
# Import QR code.
# Print a welcome message.
# Start an infinite loop.
# Ask user how many qr code they want to generate.
# Ask user for colors.
# Ask user to enter foreground color.
# Ask user to enter background color.
# Loop to generate multiple QR codes.
# Ask user for the text or URL for each QR codes.
# Generate a unique filename.
# Create a QR code object.
# Add data to the QR code.
# Create the image with chosen colors.
# Save the image file
# print result


import qrcode

print("=== QR Code Generator ===")

while True:
    try:
        count = int(input("How many QR codes do you want to generate? "))
        if count < 1:
            print("Please enetr a number greater than 0.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a number.")

print("\nChoose colors for your QR codes:")

fill_color = input(
    "Enter the foreground color (default: black): ").strip() or "black"
back_color = input(
    "Enter the background color (default: white): ").strip() or "white"

for i in range(1, count + 1):
    data = input(f"\nEnter text or URL for the QR code #{i}: ").strip()

    filename = input("Enter filename (without extension): ").strip()
    filename = f"{filename}.png"

    qr = qrcode.QRCode(box_size=10, border=4)

    qr.add_data(data)

    image = qr.make_image(fill_color=fill_color, back_color=back_color)

    image.save(filename)
    print(f"✔️QR code saved as {filename}")

print("\n🎉 All QR codes have been generated!")
