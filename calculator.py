import sys

def main():
    script = sys.argv[0]
    operation = sys.argv[1]
    assert operation in ['--add', '--subtract', '--multiply', '--divide'], "Incorrect operation specified:\t" + operation
    args = sys.argv[2:]
    assert len(args) == 2, f"Two numbers required, {len(args)} given"
    try:
        args_num = [float(arg) for arg in args]
    except ValueError:
        print("Provided arguments cannot be converted to float")
        return
    print(calculate(operation, args_num))

def calculate(operation = str, args = list):
    if operation == '--add':
        return args[0] + args[1]
    if operation == '--subtract':
        return args[0] - args[1]
    if operation == '--multiply':
        return args[0] * args[1]
    if operation == '--divide':
        return args[0] / args[1]

if __name__ == '__main__':
    main()
