import sys
import numpy as np

def main():
    script = sys.argv[0]
    filenames = sys.argv[1:]
    assert len(filenames) > 0, "No files provided"
    data = np.loadtxt(filenames[0], delimiter = ',')
    shape_0 = data.shape
    equal = True
    for file in filenames:
        data = np.loadtxt(file, delimiter = ',')
        shape = data.shape
        if shape != shape_0:
            equal = False
    print("Are all provided files equal: " + str(equal))

if __name__ == '__main__':
    main()
