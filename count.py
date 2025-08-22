import sys
import glob

def main():
    script = sys.argv[0]
    filenames = sys.argv[1:]
    if len(filenames) == 0:
        length = 0
        for line in sys.stdin:
            length += 1
        print(f"Total stdin length: {length}")
    else:
        total = 0
        for file in filenames:
            total += count_lines(file)
        print(f"Total length: {total}")
            
def count_lines(file):
    f = open(file, "r")
    length = len(f.readlines())
    f.close()
    print(f"{file} has {length} lines")
    return length

if __name__ == '__main__':
    main()
