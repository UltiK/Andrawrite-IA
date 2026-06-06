from PIL import Image
import numpy
import torch

size = 28, 28
rgb_weights = [.2989, .5870, .1140]

fp = input("Donnez le lien du fichier image : ")
image = Image.open(fp)
image.show()
print(image)
img2 = image.resize(size)
img2.save("2.png")
img2.show()
print(img2)
image = img2
rgb_matrix = numpy.asarray(image)
tensor = numpy.dot(rgb_matrix, rgb_weights)
new_im = Image.fromarray(tensor)
new_im = new_im.convert("L")
new_im.show()
