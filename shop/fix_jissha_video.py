"""実写版の場面動画: Geminiの動画の下を場面写真で継ぎ足し、ぽち袋は写真の本物の絵にする(2026-12-10 アメショ)。
使い方: 1) 動画の1コマ目と写真をSIFTで合わせて M.npy を作る  2) python3 fix_jissha_video.py 動画 写真 出力
ボールを消す位置・ぽち袋の範囲はアメショ用の数字なので、ほかの場面では直すこと"""
import cv2, numpy as np, subprocess, sys
V, S, OUT = sys.argv[1:4]
M = np.load('M.npy'); W, H = 1280, 784
st = cv2.imread(S)
# 紙のボールを消す(左の床をコピー)
patch = st[880:1045, 455:585].copy(); 
mk = np.zeros(patch.shape[:2], np.float32); mk[10:-10, 10:-10] = 1; mk = cv2.GaussianBlur(mk, (21, 21), 0)[..., None]
st[880:1045, 600:730] = (patch * mk + st[880:1045, 600:730] * (1 - mk)).astype(np.uint8)
bg = cv2.warpAffine(st, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
# 動画を上に重ねるマスク(下のはしをなめらかに)
mv = np.ones((720, W), np.float32); f = 18
mv[720 - f:] = np.linspace(1, 0, f)[:, None]
mv = mv[..., None]
# ぽち袋と木の台は写真のものを使う(本物の絵)
me = np.zeros((H, W), np.float32); me[470:, 905:1180] = 1
me = cv2.GaussianBlur(me, (31, 31), 0)[..., None]
cap = cv2.VideoCapture(V)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
while True:
    ok, fr = cap.read()
    if not ok: break
    c = bg.copy()
    c[:720] = fr.astype(np.float32) * mv + c[:720] * (1 - mv)
    c = c * (1 - me) + bg * me
    p.stdin.write(np.clip(c, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
