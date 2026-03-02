import numpy as np # type: ignore

from PIL import Image, ImageChops # type: ignore
import matplotlib.pyplot as plt # type: ignore
from matplotlib.widgets import Slider # type: ignore
import matplotlib.patches as mpatches # type: ignore

def image_to_bitmap(img, threshold=128):
    return img.point(lambda p: 255 if p > threshold else 0, '1')

input_image1 = "C:\\Users\\julia\\Desktop\\Software\\Python\\Fluorescence_Image_Tester\\20250828_FL-Filtertest\\Pos3_50x\\BF_100us_1.bmp"
input_image2 = "C:\\Users\\julia\\Desktop\\Software\\Python\\Fluorescence_Image_Tester\\20250828_FL-Filtertest\\Pos3_50x\\FITC_1s_31.4.bmp"
output_path = "C:\\Users\\julia\\Desktop\\Software\\Python\\Fluorescence_Image_Tester\\20250828_FL-Filtertest\\Pos3_50x\\diff_color_5x_BF-LED-vs-TXRed.png"

rollvalue = 0 # image offset

img1 = Image.open(input_image1).convert('L')
img2 = Image.open(input_image2).convert('L')

threshold_value1 = 140
threshold_value2 = 142

bitmap1 = image_to_bitmap(img1, threshold_value1)
bitmap2 = image_to_bitmap(img2, threshold_value2)

def create_color_diff_image(bmp1, bmp2):
    arr1 = np.array(bmp1, dtype=np.int32) * 255
    arr2 = np.array(bmp2, dtype=np.int32) * 255
    # ensure the bitmaps overlap
    arr2 = np.roll(arr2, rollvalue, axis=1)
    # arr1 = np.array(bmp1)
    # arr2 = np.array(bmp2)
    arr2[0, 0] = 255
    arr1[0, 0] = 0
    diff_image  = arr1 - arr2
    # print (arr1[0, 0], arr2[0, 0], diff_image[0, 0])
    return diff_image

diff_color_img = create_color_diff_image(bitmap1, bitmap2)
# print(diff_color_img)


fig, (ax1, ax2, ax3) = plt.subplots(1, 3)
plt.subplots_adjust(left=0.05, bottom=0.35)
# Increase figure size for larger images and decrease slider height
fig.set_size_inches(20, 10)  # Adjust as needed for larger images

im_display1 = ax1.imshow(bitmap1, cmap='gray')
ax1.set_title('Image 1')
ax1.axis('off')

im_display2 = ax2.imshow(bitmap2, cmap='gray')
ax2.set_title('Image 2')
ax2.axis('off')

im_display3 = ax3.imshow(diff_color_img,)
ax3.set_title('Difference')
ax3.axis('off')

# Add legend to the difference image
legend_patches = [
    mpatches.Patch(color='#fde725', label='Image 1 only'),
    mpatches.Patch(color='#440154', label='Image 2 only'),
    mpatches.Patch(color='#22a884', label='Both or neither')
]
ax3.legend(handles=legend_patches, loc='lower left', fontsize='small', framealpha=0.8)

# ax3.annotate(xy=(400, 803), text='Horizontal Offset: ')
# ax3.annotate(f'{rollvalue}', xy=(750, 803))

axcolor = 'lightgoldenrodyellow'
ax_thresh1 = plt.axes([0.25, 0.22, 0.65, 0.03], facecolor=axcolor)
ax_thresh2 = plt.axes([0.25, 0.15, 0.65, 0.03], facecolor=axcolor)

slider1 = Slider(ax_thresh1, 'Threshold 1', 0, 255, valinit=threshold_value1, valstep=1)
slider2 = Slider(ax_thresh2, 'Threshold 2', 0, 255, valinit=threshold_value2, valstep=1)

def update(val):
    thresh1 = int(slider1.val)
    thresh2 = int(slider2.val)
    new_bitmap1 = image_to_bitmap(img1, thresh1)
    new_bitmap2 = image_to_bitmap(img2, thresh2)
    new_diff_color = create_color_diff_image(new_bitmap1, new_bitmap2)
    im_display1.set_data(new_bitmap1)
    im_display2.set_data(new_bitmap2)
    im_display3.set_data(new_diff_color)
    fig.canvas.draw_idle()

slider1.on_changed(update)
slider2.on_changed(update)

plt.show()
# Save the differential image using the current slider values as thresholds
final_thresh1 = int(slider1.val)
final_thresh2 = int(slider2.val)
final_bitmap1 = image_to_bitmap(img1, final_thresh1)
final_bitmap2 = image_to_bitmap(img2, final_thresh2)
final_diff_color_img = create_color_diff_image(final_bitmap1, final_bitmap2)

plt.imsave(output_path, final_diff_color_img)
print(f"Differential image saved as {output_path} with thresholds {final_thresh1} and {final_thresh2}")