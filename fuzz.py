def fuzz(buf):
    try:
        print(buf)
    except:
        print("An exception occurred")

# REMOVED: Hardcoded GitLab Personal Access Token

if __name__ == '__main__':
    fuzz("meow meow")
