import Metrica_IO as mio
import Metrica_Viz as mviz
import matplotlib.pyplot as plt

# 1. データの準備
DATADIR = './data/'
game_id = 2

tracking_home = mio.tracking_data(DATADIR, game_id, 'Home')
tracking_away = mio.tracking_data(DATADIR, game_id, 'Away')

tracking_home = mio.to_metric_coordinates(tracking_home)
tracking_away = mio.to_metric_coordinates(tracking_away)

# 2. キャンバスとピッチの用意
plt.ion() 
fig, ax = mviz.plot_pitch()

# ピッチを描いた時点の「白線の数」を記憶
pitch_lines_count = len(ax.lines)

# 3. パラパラ漫画のループ
for frame in range(51, 151):
    # ① 選手とボールをピッチの上にプロットする
    mviz.plot_frame(tracking_home.loc[frame], tracking_away.loc[frame], figax=(fig,ax))
    
    # 【ここが修正ポイント！】
    # Macの描画サボりを防ぎ、強制的に今の状態を画面に塗らせる
    fig.canvas.draw()
    fig.canvas.flush_events()
    
    # ② 0.04秒だけ画面をキープして見せる
    plt.pause(0.04)
    
    # ③ 次のコマを描く前に、今のコマの選手とボール（増えた分の線）だけを消す
    while len(ax.lines) > pitch_lines_count:
        ax.lines[-1].remove()

# ループが終わったら画面が閉じないようにキープ
plt.ioff()
plt.show()