import imageio.v3 as iio

filenames=['chicklet1.png','chicklet2.png','chicklet3.png','chicklet4.png']
images=[]

for file in filenames:
    images.append(iio.imread(file))

iio.imwrite('chick.gif',images,duration = 500, loop=0)