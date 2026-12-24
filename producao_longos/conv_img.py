"""PNGs do Codex (uploads/RAPVOZ/rapvoz_longos/LN) -> LN/hf/assets/img/LN_k.jpg 1920x1080 (corte central)"""
import sys, glob, os, cv2
L = sys.argv[1]; src = f'/mnt/user-data/uploads/RAPVOZ/rapvoz_longos/{L}'; dst = f'/home/claude/longos2/{L}/hf/assets/img'
os.makedirs(dst, exist_ok=True); n = 0
for f in sorted(glob.glob(f'{src}/*.png')):
    a = cv2.imread(f); h, w = a.shape[:2]; s = max(1920 / w, 1080 / h)
    a = cv2.resize(a, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)
    y = (a.shape[0] - 1080) // 2; x = (a.shape[1] - 1920) // 2
    a = a[y:y + 1080, x:x + 1920]; nome = os.path.basename(f)[:-4]
    cv2.imwrite(f'{dst}/{nome}.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 90]); n += 1
    b = cv2.resize(cv2.GaussianBlur(cv2.resize(a, (480, 270)), (0, 0), 9), (1920, 1080))
    b = cv2.convertScaleAbs(b, alpha=0.45, beta=0)
    cv2.imwrite(f'{dst}/{nome}_blur.jpg', b, [cv2.IMWRITE_JPEG_QUALITY, 85])
print(L, n, 'imagens', w, 'x', h)
