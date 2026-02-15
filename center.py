from pynput import mouse, keyboard



def Start():
    print(f'Im running!!!')
    global mouse_listener
    global keyboard_listener

    mouse_listener.start()
    keyboard_listener.start() 

    mouse_listener.join()
    keyboard_listener.join()


def DetectSquare(x, y, square_size = 114, starting_point = (280, 80)):
    x = 8 * player  + ((-1)**player) *  (x - starting_point[0]) // square_size
    y = 1 + (7 * (1 - player) + ((-1) ** (1 - player)) * ((y - starting_point[1]) // square_size))
    x = chr(ord('a') + x)
    
    return x, y



def on_click(x, y, button, pressed):
    global active
    if not active: 
        return
    if pressed and button == mouse.Button.left:
        if x <= 1192 and x >= 280 and y >= 80 and y <= 992:
            xc, yc, = DetectSquare(x, y)
            print(f"left click at ({xc}, {yc}). Im on the board. Original click is {x}, {y}")
        else:
            print(f'Not on the board. You clicked on {(x, y)}')

def Quit():
    global mouse_listener
    global keyboard_listener
    print("stopped")
    if mouse_listener:
        mouse_listener.stop()
        keyboard_listener.stop()
        return

#0 in player means white, 1 means black
def on_press(key):
    global active
    global player
    if hasattr(key, 'char'):
        if key.char == "q":
            Quit()
        elif key.char == "w" and not active:
            active = True
            print(f'Starting White')
            player = 0
            return
        elif key.char == "b" and not active:
            active = True
            print(f'Starting Blck')
            player = 1
            return
        elif key.char == "f" and active:
            active = False
            print("frozen")
            return
        else:
            return 
        

mouse_listener = mouse.Listener(on_click=on_click)
keyboard_listener = keyboard.Listener(on_press=on_press)
active = False
player = None

def main():
    Start()

if __name__ == "__main__":
    main()
