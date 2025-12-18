import random
import json

# チーム
teamA = []
teamB = []

# デフォルトチームの取得
def get_default_team(jsonData:dict):
    global teamA, teamB
    defalutTeam = jsonData["default"]
    teamA = defalutTeam["teamA"]
    teamB = defalutTeam["teamB"]

# 学年ごとのメンバー取得
def get_members_by_grade(jsonData:dict, grade:str):
    return jsonData[grade]

# チーム割り当て
def assign_team(members:list):
    global teamA, teamB
    # ランダムに並び替える
    random.shuffle(members)
    # チームに割り当てる
    for index, member in enumerate(members):
        if index % 2 == 0:
            teamA.append(member)
        else:
            teamB.append(member)

# チーム表示
def display_teams():
    global teamA, teamB
    print(f"Team A:{teamA}")
    print(f"Team B:{teamB}")

# メイン処理
if __name__ == "__main__":
    # ファイル名
    filename = "data/members.json"
    # JSONデータの読み込み
    jsonData = json.load(open(filename, "r", encoding="utf-8"))
    # デフォルトチームの取得
    get_default_team(jsonData)
    for i in range(1,5):
        # チーム割り当て
        temp = get_members_by_grade(jsonData, f"B{i}")
        assign_team(temp)
    # チーム表示
    display_teams()