import sys
import glob

def main():
    '''
    Reads a string suffix-name argument from the CLI and outputs a list of filenames in current folder ending with this suffix.
    ---
    Example:
    $python ls.py txt
    doc.txt
    lump.txt
    '''
    script = sys.argv[0]
    assert len(sys.argv) > 1, "No suffix is provided"
    pattern = sys.argv[1]
    for filename in glob.glob(f'*{pattern}'):
        print(filename)

if __name__ == '__main__':
    main()
