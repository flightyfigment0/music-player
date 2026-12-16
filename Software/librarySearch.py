
import os

audioFormats = (
    '.mp3',
    '.flac',
    '.wav',
    '.ogg',
    '.m4a',
    '.aac'
)


def searchMusic(target, query):

    results = []

    query = query.lower()

    for root, dirs, files in os.walk(target):

        for filename in files:

            if filename.lower().endswith(audioFormats):

                if query in filename.lower():

                    path = os.path.join(root, filename)

                    results.append((
                        filename,
                        False,
                        path
                    ))

    return results
