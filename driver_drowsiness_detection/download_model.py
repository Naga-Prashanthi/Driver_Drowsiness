import urllib.request
import bz2
import os

url = "http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2"
zip_path = "shape_predictor_68_face_landmarks.dat.bz2"
dat_path = "shape_predictor_68_face_landmarks.dat"

if not os.path.exists(dat_path):
    print("Downloading the model... this may take a minute or two (approx. 60MB).")
    urllib.request.urlretrieve(url, zip_path)
    print("Download complete! Extracting...")
    
    with bz2.BZ2File(zip_path, 'rb') as source, open(dat_path, 'wb') as target:
        for data in iter(lambda: source.read(100 * 1024), b''):
            target.write(data)
            
    print("Extraction complete!")
    os.remove(zip_path)
else:
    print("Model already exists.")
