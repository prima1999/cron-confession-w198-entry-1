from os import makedirs
CONFESSION = "Sorry, I confused a month with a minute: your inbox got 1,440 copies of my monthly report today, each proudly announcing 'nothing happened.'"
def confess():
    destination = "/output/entry.txt"
    makedirs("/output", exist_ok=True)
    with open(destination, "w", encoding="utf-8") as stream:
        stream.write(CONFESSION)
if __name__ == "__main__":
    confess()
