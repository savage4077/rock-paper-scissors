import random

def get_computer_choice():
    choices = ["石头", "剪刀", "布"]
    return random.choice(choices)

def get_winner(player, computer):
    if player == computer:
        return "平局"
    wins = {"石头": "剪刀", "剪刀": "布", "布": "石头"}
    if wins[player] == computer:
        return "你赢了"
    return "电脑赢了"

def get_player_choice():
    valid = ["石头", "剪刀", "布"]
    while True:
        choice = input("请输入：石头、剪刀 或 布（输入 q 退出）：")
        if choice == "q":
            return None
        if choice in valid:
            return choice
        print("输入无效，请重新输入！")

def play():
    scores = {"你": 0, "电脑": 0, "平局": 0}

    print("=== 石头剪刀布 ===")
    while True:
        player = get_player_choice()
        if player is None:
            break

        computer = get_computer_choice()
        result = get_winner(player, computer)

        print(f"电脑选择了：{computer}")
        print(f"结果：{result}")

        if result == "你赢了":
            scores["你"] += 1
        elif result == "电脑赢了":
            scores["电脑"] += 1
        else:
            scores["平局"] += 1

        print(f"比分 → 你:{scores['你']}  电脑:{scores['电脑']}  平局:{scores['平局']}")
        print()

    print("=== 游戏结束 ===")
    print(f"最终比分 → 你:{scores['你']}  电脑:{scores['电脑']}  平局:{scores['平局']}")

play()
