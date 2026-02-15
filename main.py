import screenshots as sc
import center as cen

import winsound
import time
import cv2
def main():

    cen.mouse_listener.start()
    cen.keyboard_listener.start()

    #sc.TakeBoard() #If no image of the board exists, this this spawns it
    grid_img = cv2.imread("image.png")
    grid = sc.CreateGrid(grid_img)

    while cen.mouse_listener.is_alive():
        if cen.active: 
            time.sleep(2)
            winsound.Beep(1000, 500)  
            for i in range(8):
                for j in range(8):
                    grid[i, j].Save()

    cen.mouse_listener.join()
    cen.keyboard_listener.join()


if __name__ == f'__main__':
    main()