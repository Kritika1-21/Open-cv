import cv2
cap = cv2.VideoCapture(0)

frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*'XVID')

recorded = cv2.VideoWriter('recorded.avi', codec, 20.0, (frame_width, frame_height))

while(True):
    success,image = cap.read()
    if not success:
        break
    recorded.write(image)
    cv2.imshow('frame1', image) 
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
recorded.release()
cv2.destroyAllWindows()


