"""
猜数字游戏 - 你的第一个 Python 项目

电脑随机想一个 1 到 100 之间的整数，你来猜。
每次猜测后，程序会提示「太大了」或「太小了」。
"""
import random

def play_game():
    """运行一局猜数字游戏。"""
    secret = random.randint(1, 100)
    attempts = 0
    print("=" * 40)
    print("  欢迎来到猜数字游戏！")
    print("  我已经想好了一个 1 到 100 之间的数字。")
    print("  看看你能用几次猜中？")
    print("=" * 40)
    while True:
        guess_text = input("\n请输入你的猜测（1-100）：").strip()
        if not guess_text.isdigit():
            print("请输入一个有效的整数。")
            continue
        guess = int(guess_text)
        if guess < 1 or guess > 100:
            print("数字需要在 1 到 100 之间。")
            continue
        attempts += 1
        if guess < secret:
            print("太小了，再试一次！")
        elif guess > secret:
            print("太大了，再试一次！")
        else:
            print(f"\n恭喜！你猜对了！答案是 {secret}。")
            print(f"你一共猜了 {attempts} 次。")
            break

if __name__ == "__main__":
    play_game()
