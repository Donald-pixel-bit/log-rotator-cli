def rotate_log(filename, max_mb=10, compress=False):
    mode = "gzip" if compress else "plain"
    return f"Rotating {filename} at {max_mb}MB ({mode})"

if __name__ == "__main__":
    assert "gzip" in rotate_log("app.log", compress=True)
    print(rotate_log("app.log", compress=True))
