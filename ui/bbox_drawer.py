import cv2

def draw_aesthetic_box(image, x1, y1, x2, y2, class_name, conf,
                       color=(255,0,0), thickness=2):

    cv2.rectangle(image,(x1,y1),(x2,y2),color,thickness)

    label = f'{class_name} {conf:.2f}'
    label_size,_ = cv2.getTextSize(label,
                                   cv2.FONT_HERSHEY_SIMPLEX,
                                   0.5,1)

    y1_label = max(y1, label_size[1] + 10)

    cv2.rectangle(image,
        (x1, y1_label - label_size[1] - 10),
        (x1 + label_size[0], y1_label),
        color, cv2.FILLED)

    cv2.putText(image,label,(x1,y1_label-5),
                cv2.FONT_HERSHEY_SIMPLEX,0.5,
                (255,255,255),1)