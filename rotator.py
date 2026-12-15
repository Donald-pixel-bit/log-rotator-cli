def rotate_log(filename, max_mb=10):
    return f"Rotating [filename} at {max_mb}MB"

if __name__ == "__main__:
    print(rotate_log("app.log"))
