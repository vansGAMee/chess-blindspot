# ♟️ chess-blindspot

A lightweight, blazing-fast local PGN parser for Linux/Arch Linux. It processes thousands of your chess matches in milliseconds and filters out your defeats so you can find your systematic opening blindspots.

## 🚀 How it works & AI Integration

1. **Find systematic errors:** Run the script to get your most frequent losing lines. The tool automatically generates custom links to **OpeningTree** so you can visually check your mistakes on the board.
2. **Drop into any AI:** You can manually copy the generated text and drop it into **any AI tool (DeepSeek, ChatGPT, Claude, etc.)** right now to get an instant, personalized chess coach analysis.
3. **Coming Soon (v2.0):** I will soon add a feature to do this directly via **API keys**. This means the script will send the data in the background, so you **won't need to upload heavy text files to DeepSeek** and clutter your context window manually.

## 📦 Installation & Usage (Arch Linux)

1. Install dependencies:
```bash
sudo pacman -S python-pip --noconfirm
pip install python-chess --break-system-packages
```

2. Open `chess_analytics.py`, set your nickname in `TARGET_USERNAMES`, and drop your `.pgn` files into the folder.

3. Run the tool:
```bash
python chess_analytics.py
```

## 📄 License
MIT
