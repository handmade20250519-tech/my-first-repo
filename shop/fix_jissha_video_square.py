"""実写版の場面動画(左右をぼかして渡した正方形の写真用。2026-12-10 ジャック): 真ん中の正方形を切り出し、ぽち袋は写真の本物の絵にする。
M.npy は場面写真→動画1コマ目のSIFT。ぽち袋の範囲はジャック用の数字"""
import cv2, numpy as np, subprocess, sys
V, S, OUT = sys.argv[1:4]
M = np.load('M.npy')
st = cv2.warpAffine(cv2.imread(S), M, (1280, 720), flags=cv2.INTER_AREA).astype(np.float32)
me = np.zeros((720, 1280), np.float32); me[395:, 780:1000] = 1
me = cv2.GaussianBlur(me, (31, 31), 0)[..., None]; me[:, 1000:] = 0
cap = cv2.VideoCapture(V)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '720x720', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
while True:
    ok, fr = cap.read()
    if not ok: break
    c = fr.astype(np.float32) * (1 - me) + st * me
    p.stdin.write(np.clip(c[:, 280:1000], 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
