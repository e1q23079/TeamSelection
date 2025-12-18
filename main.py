import random

# チーム
teamA = []
teamB = []

# チーム割り当て
def assign_team(members:list):
    # ランダムに並び替える
    random.shuffle(members)
    for index, member in enumerate(members):
        if index % 2 == 0:
            teamA.append(member)
        else:
            teamB.append(member)

# メイン処理
if __name__ == "__main__":
    members = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank"]
    assign_team(members)
    print("Team A:", teamA)
    print("Team B:", teamB)