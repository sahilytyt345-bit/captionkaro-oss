import argparse, pathlib, sys
from .srt import parse_srt, clean_cues, to_srt
from .hooks import hook_ideas

def main(argv=None):
    p=argparse.ArgumentParser(prog="captionkaro-oss")
    sub=p.add_subparsers(dest="cmd", required=True)
    c=sub.add_parser("clean"); c.add_argument("input"); c.add_argument("-o","--output")
    h=sub.add_parser("hooks"); h.add_argument("input")
    a=p.parse_args(argv)
    cues=parse_srt(pathlib.Path(a.input).read_text(encoding="utf-8"))
    if a.cmd=="clean":
        out=to_srt(clean_cues(cues))
        if a.output: pathlib.Path(a.output).write_text(out,encoding="utf-8")
        else: sys.stdout.write(out)
    else:
        for idea in hook_ideas(cues): print("-",idea)
if __name__=="__main__": main()
