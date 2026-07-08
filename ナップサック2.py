import time 

# 品物の価格
item_price = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

# 各品物の重さ（容量）
item_capacity = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]

# 開始時間を記録
start = time.time()

# ナップサックの最大容量
capacity = 45

# 品物数
n = len(item_price)

# DPテーブル作成
# dp[i][w] = 最初のi個の品物で、容量w以内のときの最大価格
dp = [[0] * (capacity + 1) for _ in range(n + 1)]

# DPテーブルを順に埋める
for i in range(1, n + 1):
    for w in range(capacity + 1):

        # 現在の品物が容量以内に入る場合
        if item_capacity[i - 1] <= w:
            dp[i][w] = max(
                dp[i - 1][w],  # 入れない場合
                dp[i - 1][w - item_capacity[i - 1]] + item_price[i - 1]  # 入れる場合
            )
        else:
            # 容量オーバーなので入れない
            dp[i][w] = dp[i - 1][w]

# 選択された品物を復元するための処理
w = capacity
selected = []

# 後ろからDPテーブルをたどって選ばれた品物を特定
for i in range(n, 0, -1):

    # 値が変わっている場合、その品物が選ばれたと判断
    if dp[i][w] != dp[i - 1][w]:
        selected.append(i)  # 品物番号（1始まり）
        w -= item_capacity[i - 1]  # 残り容量を更新

# 正しい順番（昇順）に並び替え
selected.reverse()

# 終了時間を記録
end = time.time()

# 結果出力
print("最大価格は" + str(dp[n][capacity]) + "である")
print("選んだ品物は" + str(selected) + "である")
print("処理時間は" + str(end - start) + "秒である")
