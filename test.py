from pandas import DataFrame

import Metrica_IO as mio
import Metrica_Viz as mviz
import matplotlib.pyplot as plt

# データの場所と試合IDを指定
DATADIR = './data/'
game_id = 2

# データの読み込み
tracking_home: DataFrame = mio.tracking_data(DATADIR, game_id, 'Home')
tracking_away = mio.tracking_data(DATADIR, game_id, 'Away')

# 【ここを追加！】座標を割合(0~1)から実寸(メートル)に変換する
tracking_home = mio.to_metric_coordinates(tracking_home)
tracking_away = mio.to_metric_coordinates(tracking_away)

# ピッチの描画
fig, ax = mviz.plot_pitch()

# 【ここを追加！】データフレームのカラム名を確認する
print(tracking_home.columns.tolist())
print(tracking_away.columns.tolist())

# 1フレーム目ではなく、キックオフ(51フレーム目)を描画する
mviz.plot_frame(tracking_home.loc[51], tracking_away.loc[51], figax=(fig,ax))
# 【ここを追加！】ホームチームの「背番号10番」の選手が、
# キックオフから1分間（51〜4551フレーム）走った軌跡を黒い点で描く
ax.plot(tracking_away['ball_x'].loc[51:4551], tracking_away['ball_y'].loc[51:4551], 'k.', markersize=2)

plt.show()