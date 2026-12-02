import cv2
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW) #open camera
while True:
    ok, frame = cap.read() # read frame from camera
    if not ok:
        print("camera not working")
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # change color to gray, AND COLOR_BGR2HSV, COLOR_BGR2RGB, COLOR_BGR2XYZ, COLOR_BGR2YUV, COLOR_BGR2YCrCb, COLOR_BGR2Lab, COLOR_BGR2Luv, COLOR_BGR2HLS, COLOR_BGR2HSV_FULL, COLOR_BGR2YUV_I420, COLOR_BGR2YUV_YV12
    cv2.imshow('Camera', frame) # display frame_
    cv2.imshow('Gray', gray) # display gray frame
    
    if cv2.waitKey(1) & 0xFF == ord('q'): # wait for 'q' key to exit
        break
    
    cap.release() # release camera
    cv2.destroyAllWindows() # close all windows