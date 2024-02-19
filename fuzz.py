def fuzz(buf):
    try:
        print(buf)
    except:
        print("An exception occurred")


if __name__ == '__main__':
    fuzz("meow meow")
