import screenshots as sc
import center as cen
import time
def main():

    cen.mouse_listener.start()
    cen.keyboard_listener.start()

    while cen.mouse_listener.is_alive():
        if cen.active:   
            sc.main()
        time.sleep(0.5)

    cen.mouse_listener.join()
    cen.keyboard_listener.join()


if __name__ == f'__main__':
    main()