from PIL import Image
import os

def image_to_hadoop_format(image_path, output_txt="input/image_data.txt"):
    img = Image.open(image_path)
    pixels = img.load()
    width, height = img.size

    os.makedirs("input", exist_ok=True)

    with open(output_txt, "w") as f:
        for y in range(height):
            for x in range(width):
                r, g, b = pixels[x, y][:3]
                f.write(f"{x},{y}\t{r},{g},{b}\n")

    print(f"Image converted to Hadoop input at {output_txt}")
