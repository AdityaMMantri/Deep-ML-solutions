
def calculate_brightness(img):
    if not img:
        return -1
    
    cols = len(img[0])

    if cols == 0:
        return -1
    total=0
    count=0

    for row in img:
        if len(row) != cols:
            return -1
        for pixel in row:
            if pixel < 0 or pixel > 255:
                return -1
            total+=pixel
            count+=1
    return round(total/count,2)
            
