import os
from compare_images import compare_images

def recommend_products(user_img_path, product_dir="products"):
    recommendations = []
    for filename in os.listdir(product_dir):
        if filename.endswith(".jpg") or filename.endswith(".png"):
            product_path = os.path.join(product_dir, filename)
            score = compare_images(user_img_path, product_path)
            recommendations.append((filename, score))

    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations[:3]