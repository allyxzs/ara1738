import json, sys
from .core import analyze, DEMO, grafico_svg, VERSION
def main(argv=None):
    args = [x for x in (argv if argv is not None else sys.argv[1:]) if not x.startswith("--lang=")]
    if not args: print("usage: ara1738 demo|track <file.json>|grafico [path]|serve|--version", file=sys.stderr); return 2
    try:
        if args[0] in ("--version", "version"): print(f"ara1738 {VERSION}")
        elif args[0] == "demo": print(json.dumps(analyze(DEMO), indent=2, ensure_ascii=False))
        elif args[0] == "track":
            with open(args[1], encoding="utf-8") as f: data = json.load(f)
            print(json.dumps(analyze(data), indent=2, ensure_ascii=False))
        elif args[0] == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8") as f: f.write(grafico_svg())
            print("wrote " + path)
        elif args[0] == "serve":
            from .server import serve; serve()
        else: print("unknown command " + args[0], file=sys.stderr); return 2
    except Exception as e:
        print("error:", e, file=sys.stderr); return 1
    return 0
