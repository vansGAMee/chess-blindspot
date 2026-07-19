import chess.pgn
import io
from collections import Counter

# НАСТРОЙКА: Впиши сюда свой точный ник на Chess.com
YOUR_USERNAME = "IvanKulkin"
PGN_FILE_PATH = "IvanKulkin-white.pgn"

def analyze_losses():
    white_loss_lines = []
    black_loss_lines = []
    
    total_games = 0
    analyzed_losses = 0

    print("⏳ Читаю и анализирую твои 3000 партий... Подожди пару секунд...")

    with open(PGN_FILE_PATH, "r", encoding="utf-8", errors="ignore") as pgn_file:
        while True:
            game = chess.pgn.read_game(pgn_file)
            if game is None:
                break
            
            total_games += 1
            headers = game.headers
            result = headers.get("Result", "*")
            white_player = headers.get("White", "").lower()
            black_player = headers.get("Black", "").lower()
            
            is_white = white_player == YOUR_USERNAME.lower()
            is_black = black_player == YOUR_USERNAME.lower()
            
            # Фильтруем ТОЛЬКО твои поражения
            is_loss = (is_white and result == "0-1") or (is_black and result == "1-0")
            
            if is_loss:
                analyzed_losses += 1
                # Собираем первые 8 ходов (16 полуходов) партии
                board = game.board()
                moves_list = []
                for i, move in enumerate(game.mainline_moves()):
                    if i >= 16:  # Ограничение на первые 8 ходов
                        break
                    moves_list.append(board.san(move))
                    board.push(move)
                
                # Собираем ходы в одну красивую строку
                moves_string = " ".join(moves_list)
                
                if is_white:
                    white_loss_lines.append(moves_string)
                elif is_black:
                    black_loss_lines.append(moves_string)

    # Считаем дубликаты самых частых проигрышных дебютов
    top_white_losses = Counter(white_loss_lines).most_common(15)
    top_black_losses = Counter(black_loss_lines).most_common(15)

    # Записываем концентрированный отчет для нейросети
    output_filename = "report_for_ai.txt"
    with open(output_filename, "w", encoding="utf-8") as out:
        out.write(f"=== АНАЛИТИКА ШАХМАТНЫХ СЛИВОВ ДЛЯ ИИ ===\n")
        out.write(f"Всего партий в базе: {total_games}\n")
        out.write(f"Из них проиграно и проанализировано: {analyzed_losses}\n\n")
        
        out.write("❌ ТОП-15 СЛИВНЫХ ДЕБЮТНЫХ ВЕТОК ЗА БЕЛЫХ:\n")
        out.write("(Цифра в начале — сколько раз ты точно так же проиграл в этой ветке)\n")
        for line, count in top_white_losses:
            out.write(f"[{count} раз] {line}\n")
            
        out.write("\n❌ ТОП-15 СЛИВНЫХ ДЕБЮТНЫХ ВЕТОК ЗА ЧЕРНЫХ:\n")
        for line, count in top_black_losses:
            out.write(f"[{count} раз] {line}\n")

    print(f"✅ Готово! Результаты сохранены в файл: {output_filename}")
    print("Скопируй содержимое этого файла и неси в DeepSeek или ChatGPT.")

if __name__ == "__main__":
    analyze_losses()
