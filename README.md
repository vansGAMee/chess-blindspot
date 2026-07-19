# ♟️ chess-blindspot

A lightweight, blazing-fast local parser for Linux/Arch Linux. It processes your compressed opening tree matches in milliseconds and filters out your defeats so you can find your systematic opening blindspots.

## 🚀 How it works & AI Integration

1. **Get your tree data:** You **MUST** download your aggregated match history file specifically from **OpeningTree**. Regular raw PGN files from ://chess.com are NOT needed and won't work — this tool is built exclusively to parse OpeningTree's structured data.
2. **Find systematic errors:** Drop the OpeningTree file into the folder and run the script to extract your most frequent losing lines. 
3. **Drop into any AI:** You can manually copy the generated compact text report and drop it into **any AI tool (DeepSeek, ChatGPT, Claude, etc.)** right now to get an instant, personalized chess coach analysis.
4. **Coming Soon (v2.0):** I will soon add a feature to do this directly via **API keys**. This means the script will send the data in the background, so you **won't need to upload heavy text files to DeepSeek** and clutter your context window manually.

## 📦 Installation & Usage (Arch Linux)

1. Install dependencies:
```bash
sudo pacman -S python-pip --noconfirm
pip install python-chess --break-system-packages
```

2. Open `chess_analytics.py`, set your nickname in `TARGET_USERNAMES`, and place your OpeningTree file into the project folder.

3. Run the tool:
```bash
python chess_analytics.py
```

## 📄 License
MIT
