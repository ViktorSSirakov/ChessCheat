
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
        if not os.path.exists(f'pieces'):
            os.makedirs(f'pieces')
    def RunKernel(self):
        print(self.img)

    def Save(self):

        cv2.imwrite(f'pieces/block_{(self.x, self.y)}.png', self.img)

    def TestingColors(self):
        with open(f'pieces/square({(self.x, self.y)})', "a") as f:
            f.write(f'The mean is {self.mean}\n')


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
            b = Block(tile, j, i)
            blocks[i, j] = b
    return blocks


def main():
    time.sleep(2)
    winsound.Beep(1000, 500)
    TakeBoard()
    grid_img = cv2.imread("image.png")
    grid = CreateGrid(grid_img)
    for i in range(8):
        grid[i, 0].Save()
        grid[i, 0].TestingColors()

if __name__ == "__main__":
    main()