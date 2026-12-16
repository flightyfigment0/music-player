
import os

scan = []

audioFormats = (
    '.mp3',
    '.flac',
    '.wav',
    '.ogg',
    '.m4a',
    '.aac'
)


def scanFiles(target):

    global scan
    scan = []

    try:
        with os.scandir(target) as entries:

            for entry in entries:

                if entry.is_dir(follow_symlinks=False):
                    scan.append((entry.name, True))

                elif entry.is_file(follow_symlinks=False):
                    if entry.name.lower().endswith(audioFormats):
                        scan.append((entry.name, False))

        # Sort folders first, then files
        scan.sort(key=lambda item: (not item[1], item[0].lower()))

        return scan

    except PermissionError:
        print("Permission error")
        return []
