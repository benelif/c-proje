
def play_game(A_str, A_moves, B_str, B_moves):
    A_list = list(A_str)
    B_list = list(B_str)
    
    for idx in sorted(A_moves, reverse=True):
        if 0 <= idx < len(B_list):
            B_list.pop(idx)
    
    for idx in sorted(B_moves, reverse=True):
        if 0 <= idx < len(A_list):
            A_list.pop(idx)

    score_A = 0
    score_B = 0
    
    for i in range(16):
        ascii_A = ord(A_list[i])
        ascii_B = ord(B_list[i])
        
        if ascii_A > ascii_B:
            score_A += ascii_A - ascii_B
        elif ascii_B > ascii_A:
            score_B += ascii_B - ascii_A
            
    return f"A:{score_A}\nB:{score_B}"

if __name__ == "__main__":
    print("Player A icin veri girin ")
    A_str = input("Player A'nin 26 harfli stringi: ").strip()
    A_moves = [int(input(f"A index {i+1}: ")) for i in range(10)]

    print("\nPlayer B icin veri girin")
    B_str = input("Player B'nin 26 harfli stringi: ").strip()
    B_moves = [int(input(f"B index {i+1}: ")) for i in range(10)]

    print("\nSonuc")
    print(play_game(A_str, A_moves, B_str, B_moves))