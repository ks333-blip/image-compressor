import sys
import os
from compressor import resize_and_compress

def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <input_folder> <output_folder>")
        return

    input_folder = sys.argv[1]
    output_folder = sys.argv[2]

    if not os.path.exists(input_folder):
        print(f"❌ Input folder not found: {input_folder}")
        return

    print(f"Compressing images from '{input_folder}' → '{output_folder}' ...\n")
    resize_and_compress(input_folder, output_folder)

if __name__ == "__main__":
    main()
