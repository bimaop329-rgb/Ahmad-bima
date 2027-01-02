"""The colours of a film for a finished plate: python grade.py in.jpg out.jpg. Warm lights, violet shadows, soft contrast, richer colours, a little sharper."""
import sys, numpy as np; from PIL import Image, ImageFilter
def grade(src, dst, warm=(1.10, .94, .78), cool=(.96, .90, 1.18), sat=1.06, gain=1.28, con=1.16):
    im = Image.open(src).convert('RGB'); a = np.asarray(im, 'f') / 255; a = 1 - np.clip(1 - a, 0, 1) ** gain; l = (a @ np.array([.3, .59, .11], 'f'))[..., None]
    k = np.clip((l - .12) / .62, 0, 1); k = k * k * (3 - 2 * k); a = a * (np.array(cool, 'f') * (1 - k) + np.array(warm, 'f') * k); l2 = (a @ np.array([.3, .59, .11], 'f'))[..., None]; a = l2 + (a - l2) * sat; a = np.clip(a, 0, 1.25); a = a / (1 + np.clip(a - .82, 0, None) * .55); a = (a - .36) * con + .36
    Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')).filter(ImageFilter.UnsharpMask(1.6, 55, 2)).save(dst, quality=93)
if __name__ == '__main__': grade(*sys.argv[1:3])
