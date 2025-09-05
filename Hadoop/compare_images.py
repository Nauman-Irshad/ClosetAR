from PIL import Image
import numpy as np
import pandas as pd

def compare_images_from_excel_and_image(excel_path, img_path):
  
    img = Image.open(img_path).resize((100, 100)).convert('RGB')
    img_arr = np.array(img).astype(float)


    df = pd.read_excel(excel_path)


    df_filtered = df[(df['X'] < 100) & (df['Y'] < 100)]

 
    excel_img_arr = np.zeros((100, 100, 3), dtype=float)


    for _, row in df_filtered.iterrows():
        x, y = int(row['X']), int(row['Y'])
        r, g, b = row['R'], row['G'], row['B']
        excel_img_arr[y, x] = [r, g, b]

  
    mse = np.mean((img_arr - excel_img_arr) ** 2)


    similarity = 100 - min(mse / 255 * 100, 100)

    return round(similarity, 2)

excel_file_path = "hadoop_pixels.xlsx"  
image_file_path = "input3.png"        

similarity = compare_images_from_excel_and_image(excel_file_path, image_file_path)
print(f"Similarity: {similarity}%")
