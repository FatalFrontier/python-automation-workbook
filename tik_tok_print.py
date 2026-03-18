" docstring "
import time

def clock():
    print('Input seconds to sleep:')
    seconds = int((input('>')))
    while seconds > 0:
        print('Tick...')
        time.sleep(1)
        seconds -= 1
        if seconds == 0:
            return
        print('Tock...')
        time.sleep(1)
        seconds -= 1
clock()
