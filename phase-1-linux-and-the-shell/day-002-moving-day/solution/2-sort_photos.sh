# Make ~/inbox/photos if it isn't there, then move every .png in ~/inbox into it.
mkdir -p ~/inbox/photos
mv ~/inbox/*.png ~/inbox/photos/
