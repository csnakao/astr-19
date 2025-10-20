import numpy as np
import matplotlib.pyplot as plt
from astropy.table import Table
from astropy.io import ascii
from astropy.io import fits
import datetime
from astropy.time import Time

def main():   
    x = np.linspace(0, 2*np.pi, 1000)
    y = np.sin(x)

    data = Table([x, y], names = ['x', 'y'])
    ascii.write(data, 'table_session_5.txt', format = 'commented_header', overwrite = True)
    data_in = ascii.read('table_session_5.txt')
    print(data_in)

    # plt.plot(x,y)
    # plt.xlabel('x')
    # plt.ylabel('sin(x)')
    # plt.show()

if __name__ == "__main__":
    main()