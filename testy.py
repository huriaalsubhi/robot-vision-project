import cv2 # cv2 means OpenCV library for imread im show and imwrite...
img = cv2.imread('photo.jpg') # read image
print("image size:", img.shape)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #change color to gray
small = cv2.resize(img, (400, 300)) # resize image
gray_small = cv2.resize(gray, (400, 300)) # resize gray image
cv2.imshow('original', small) # display original image
cv2.imshow('gray', gray_small) # display gray image
cv2.waitKey(0) # wait for a key press
cv2.destroyAllWindows() # close all windows
cv2.imwrite('gray.jpg', gray_small) # save gray image