from PIL import Image, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True

img = Image.open(r'c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\shellcode.bin')
img = img.convert('L')
threshold = 128
pixels = img.load()
for y in range(0, img.height, 2):
    row = ''
    for x in range(img.width):
        p1 = pixels[x, y] < threshold
        p2 = pixels[x, y+1] < threshold if y+1 < img.height else False
        if p1 and p2: row += 'M'
        elif p1: row += '"'
        elif p2: row += ','
        else: row += ' '
    print(row)
