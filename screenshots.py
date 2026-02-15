
import numpy as np
import cv2
import pyautogui
import os
import time
import winsound


#Save images of all pieces from the homescreen
class Block:
    def __init__(self, img, x, y):
        self.img = img
        self.mean = np.mean(img)
        self.x = x
        self.y = y
    def RunKernel(self):
        print(self.img)

    def Save(self):
        if not os.path.exists(f'pieces'):
            os.makedirs(f'pieces')
        cv2.imwrite(f'pieces/block_{(self.x, self.y)}.png', self.img)


def CheckAllPieces(square_size = 114, start = (284, 80)):
    image = pyautogui.screenshot(region=(start[0], start[1], 8*square_size, 8 * square_size))
    image.save("image1.png")
    for i in range(5):
        image = pyautogui.screenshot(region=(start[0] + square_size * i, start[1], square_size, square_size))
        image.save(f'image{i}_black.png')
    for i in range(5):
        image = pyautogui.screenshot(region=(start[0] + square_size * i, start[1] + square_size * 7, square_size, square_size))
        image.save(f'image{i}_white.png')


def TakeBoard(square_size = 114, start = (284, 83)):
    image = pyautogui.screenshot(region=(start[0], start[1], 8 * square_size, 8 * square_size))
    image.save("image.png")

def CreateGrid(img, block_size=114):
    blocks = np.empty((8, 8), dtype=object)
    for i in range(8):
        for j in range(8):
            tile = img[block_size*i:block_size*(i+1), block_size*j:block_size*(j+1)]
            b = Block(tile, i, j)
            blocks[i, j] = b
            b.Save()
    return blocks

def main():

    TakeBoard()
    grid = cv2.imread("image.png")
    CreateGrid(grid)
    #os.remove("image1.png")
    #winsound.Beep(1000, 500)

if __name__ == "__main__":
    main()