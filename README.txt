Weather Classification for Autonomous Cars - live demo
=======================================================

Files: index.html, model.json, model-weights.txt (keep them together in one folder).
Double-clicking index.html does NOT work (browsers block loading the model from a file).
Serve the folder with a web server instead:

OPTION A - public website (recommended for the poster)
  GitHub Pages: new public repository -> "Add file > Upload files" -> drop these 3 files -> Commit.
  Settings -> Pages -> Source: "Deploy from a branch", branch "main", folder "/ (root)" -> Save.
  After ~1 minute the site is live at https://<your-username>.github.io/<repo-name>/

OPTION B - run it from your own PC
  1. Open a terminal in this folder.
  2. Run:   python -m http.server 8000      (Windows: py -m http.server 8000)
  3. On the PC itself, open http://localhost:8000
  4. Phones must be on the SAME Wi-Fi as the PC. Find the PC's IP address
     (Windows: ipconfig -> "IPv4 Address"; Mac: System Settings -> Wi-Fi -> Details -> IP address)
     and open http://<that-ip>:8000 on the phone.
  Note: eduroam and many university networks block phone-to-laptop connections.
  A phone hotspot from your own phone, with the PC and visitors joined to it, avoids that.

The page needs internet for fonts and the graphics-chip library; the model itself runs on the visitor's device.
