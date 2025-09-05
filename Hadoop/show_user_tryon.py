from PIL import Image
import matplotlib.pyplot as plt

def show_user_tryon(user_path, apparel_path):
    user_img = Image.open(user_path).resize((300, 400))
    apparel_img = Image.open(apparel_path).resize((300, 400))

    blended = Image.blend(user_img, apparel_img, alpha=0.5)

    plt.figure(figsize=(10,5))
    plt.subplot(1,3,1)
    plt.title("User")
    plt.imshow(user_img)
    plt.axis('off')

    plt.subplot(1,3,2)
    plt.title("Apparel")
    plt.imshow(apparel_img)
    plt.axis('off')

    plt.subplot(1,3,3)
    plt.title("Virtual Try-On")
    plt.imshow(blended)
    plt.axis('off')

    plt.tight_layout()
    plt.show()