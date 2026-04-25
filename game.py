# 我的第一个项目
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

print("=== 石头剪刀布 ===")
player = input("请输入：石头、剪刀 或 布：")
computer = get_computer_choice()
print(f"电脑选择了：{computer}")
print(get_winner(player, computer))