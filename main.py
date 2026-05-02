import sys
import qrcode

def main(text, out):
    img = qrcode.make(text)
    img.save(out)
    print(f"Saved {out}")

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python main.py "<text>" <out.png>'); sys.exit(1)
    main(sys.argv[1], sys.argv[2])