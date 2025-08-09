from PIL import Image
import os

def encrypt_image(input_path, output_path, key):
    try:
        img = Image.open(input_path)
        pixels = img.load()

        width, height = img.size
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                # Simple encryption: add key and wrap around 0-255
                pixels[x, y] = ((r + key) % 256, (g + key) % 256, (b + key) % 256)

        img.save(output_path)
        print(f"Image encrypted and saved as {output_path}")
    except Exception as e:
        print(f"Error encrypting image: {e}")


def decrypt_image(input_path, output_path, key):
    try:
        img = Image.open(input_path)
        pixels = img.load()

        width, height = img.size
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                # Reverse encryption
                pixels[x, y] = ((r - key) % 256, (g - key) % 256, (b - key) % 256)

        img.save(output_path)
        print(f"Image decrypted and saved as {output_path}")
    except Exception as e:
        print(f"Error decrypting image: {e}")


if __name__ == "__main__":
    while True:
        choice = input("\nDo you want to encrypt or decrypt an image? (e/d): ").strip().lower()
        if choice not in ["e", "d"]:
            print("Invalid choice. Please choose 'e' for encrypt or 'd' for decrypt.")
            continue

        input_file = input("Enter input image file path: ").strip()
        output_file = input("Enter output image file path: ").strip()

        try:
            key = int(input("Enter encryption key (number): "))
        except ValueError:
            print("Invalid key. Please enter a number.")
            continue

        if choice == "e":
            encrypt_image(input_file, output_file, key)
        else:
            decrypt_image(input_file, output_file, key)

        cont = input("Do you want to process another image? (yes/no): ").strip().lower()
        if cont != "yes":
            print("Exiting...")
            break
